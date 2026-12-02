# Methodology and Ethics

## 1. Data source

- **Dataset:** Student Psychological Stress Survey Dataset (University of Anbar, Iraq)
- **Contributors:** Fatima Mukhtar Hussen, Huda Muhannad Ibrahim, Ahmed Adil Nafea
- **Repository:** Mendeley Data, Version 2, published 27 March 2026
- **DOI:** 10.17632/428whwsk6c.2
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0 — verify exact variant on the Mendeley dataset page)
- **Content:** 610 university students, 15 Likert items (1 = Never ... 5 = Always) covering academic, financial, social and emotional stress, plus gender, age, marital status and stage of study.

## 2. Data cleaning and feature engineering decisions

### 2.1 Missing values and duplicates
- The raw, encoded and clustering files contain no missing values (checked in `01_data_audit.ipynb`).
- The raw file contains no duplicate rows. Two respondents share identical answer patterns in the encoded file; we kept them, because identical answers are plausible across 15 five-point items and nothing marks them as errors.

### 2.2 Encoding
- Text responses were mapped to numbers (Never = 1, Rarely = 2, Sometimes = 3, Often = 4, Always = 5). The mapped raw file matched the authors' encoded file exactly, so we used our own mapping from the raw file in `src/data_loader.py`.

### 2.3 Age outliers
- **Observation:** Ages range from 17 to 51 (median 22). Eleven respondents are over 30.
- **Check:** Their total scores ranged from 30 to 61 with a mean of 44.2, compared with a mean of 46.9 for respondents aged 30 and under. Their answers look like genuine responses, and the ages are plausible for postgraduate or mature students.
- **Decision:** We kept all 610 rows and removed no respondents. Deleting valid responses would remove real variation without evidence that they are errors.
- **Handling:** We engineered `age_group` (17-20: 175, 21-22: 212, 23-25: 169, 26+: 54) and use it in charts and models so a few extreme ages do not distort results. The original `age` column is kept for reference.
- **Caveat:** With only 11 respondents over 30, we do not draw conclusions about differences between older and younger students.

### 2.4 Small postgraduate group
- **Observation:** Only 7 respondents are postgraduates (6 master's, 1 PhD), with total scores from 40 to 57.
- **Decision:** We grouped them as `Postgraduate` in `stage_group` instead of dropping them, and keep Stage 1 to 4 as separate categories.
- **Caveat:** The group is too small for reliable statistics, so we report it descriptively and make no claims about postgraduate stress.

### 2.5 Item-to-dimension grouping and robustness checks
- **Problem:** The dataset description names four dimensions (academic, financial, social, emotional) but does not state which of the 15 items belong to which. We therefore tested the structure ourselves in `02_cleaning_features.ipynb` instead of assuming one.
- **Evidence:**
  - *Correlations:* Q9-Q10 (r = 0.76) and Q11-Q12 (r = 0.70) are the strongest pairs; Q5-Q6 is the strongest academic pair (r = 0.63). Q15 correlates with Q2 (r = 0.51) and Q5 (r = 0.50), so it behaves like an exam/sleep item rather than a separate "emotional" item.
  - *PCA (Pearson & Spearman):* Four components have eigenvalues above 1 under both Pearson (5.32, 1.78, 1.26, 1.12) and rank-based Spearman correlations (5.25, 1.76, 1.24, 1.14), explaining about 63% of the variance. The first component alone explains 35.4%, indicating a strong general stress factor.
  - *Factor analysis:* A four-factor solution with varimax rotation grouped the items into four clusters, which remained consistent under rank-based factor analysis.
- **Resulting grouping and reliability** (dimension names are our own labels based on item wording):

| Dimension | Items | Cronbach's alpha | Ordinal alpha (Spearman) | Holdout alpha (n = 305) |
|---|---|---|---|---|
| Exam and sleep strain | Q1, Q2, Q5, Q6, Q15 | 0.82 | 0.81 | 0.81 |
| Study difficulty | Q3, Q4, Q7, Q8 | 0.71 | 0.70 | 0.69 |
| Financial | Q9, Q10 | 0.86 | 0.86 | 0.86 |
| Social | Q11, Q12, Q13 | 0.76 | 0.75 | 0.77 |

- **Sensitivity checks on judgment calls and holdout generalization:**
  - *Q7 and Q8:* Under Pearson factor analysis, Q7 and Q8 cross-loaded almost equally on exam/sleep and study difficulty; under rank-based (Spearman) factor analysis, both loaded more strongly on study difficulty (0.47 vs. 0.38 for Q7; 0.51 vs. 0.35 for Q8). Alpha-if-item-deleted checks confirmed that removing Q7 drops Study difficulty alpha from 0.707 to 0.631, and removing Q8 drops it to 0.634. Both items were therefore retained in Study difficulty.
  - *Q14:* Q14 (sadness or loss of motivation) cross-loaded weakly across multiple factors (0.34, 0.38, 0.36 under rank FA), and adding it to Social (0.763 to 0.768) or Exam/sleep (0.817 to 0.819) yielded negligible reliability gain while reducing factor clarity. It is excluded from dimension averages but retained in `total_score`.
  - *Split-sample holdout check:* Splitting the dataset 50/50 (stratified, n = 305 discovery vs. n = 305 unseen holdout) confirmed stable internal consistency across splits (see table above).
  - *Missing emotional factor:* The dataset authors' "emotional" dimension did not emerge as a distinct factor in this sample.
- **Caveat:** While rank-based sensitivity tests and a 50/50 split-sample check support this 4-area structure, all 610 responses come from a single university and lack a formal confirmatory factor analysis (CFA) on an external cohort. Study difficulty (alpha 0.71) remains the weakest subscale.

### 2.6 Engineered diagnostic features
- To support counselor triage beyond raw averages (`03_eda.ipynb`), we engineered three domain indicators from the 15 items:
  - `stress_dispersion`: standard deviation across a respondent's four dimension scores, distinguishing single-source stress (high dispersion) from multi-domain stress (low dispersion).
  - `high_severity_count`: count of items rated 4 (Often) or 5 (Always) out of 15.
  - `dominant_stressor`: the respondent's highest-scoring stress dimension.

## 3. Clustering validation (04_clustering_validation.ipynb)

The dataset authors supply a K-means `Stress_Class` label (3 classes) but do not document how it was produced or validated, so we tested it ourselves instead of assuming it is meaningful.

- **Choosing K:** K-means (10 initialisations, random_state = 42) on the 15 items, which share one 1-5 scale, for K = 2 to 6:

| K | Inertia | Silhouette | Davies-Bouldin |
|---|---|---|---|
| 2 | 11501.5 | 0.194 | 1.785 |
| 3 | 10276.0 | 0.145 | 2.028 |
| 4 | 9553.8 | 0.134 | 2.167 |
| 5 | 8995.3 | 0.128 | 2.056 |
| 6 | 8601.6 | 0.127 | 2.003 |

- The elbow plot shows no sharp bend. The silhouette score (how well points fit their own cluster) is highest at K = 2 but low everywhere; a commonly cited guideline (Kaufman and Rousseeuw, 1990) treats values below about 0.25 as showing no substantial cluster structure. The scores therefore look more like a continuum than distinct natural groups.
- **Stability:** 100 bootstrap resamples, re-clustering each and comparing to the original grouping with the adjusted Rand index (ARI; 1 = identical): mean ARI 0.87 (K = 2), 0.77 (K = 3), 0.69 (K = 4); 5th percentile 0.58, 0.61, 0.44.
- **Agreement with the authors' labels:** K-means with K = 3 on standardized items reproduces their grouping with ARI 0.838 (raw items: 0.734); 577 of 610 respondents (94.6%) fall in the matching cluster. The silhouette of the authors' labels (0.142) is essentially equal to ours (0.145). We cannot confirm their preprocessing, only that a standardized K-means closely reproduces their result.
- **Group profile (mean scores, 1-5):**

| Group | Exam and sleep | Study difficulty | Financial | Social | Total (15-75) |
|---|---|---|---|---|---|
| Lower | 2.30 | 2.51 | 2.34 | 1.69 | 33.09 |
| Moderate | 3.73 | 3.49 | 2.77 | 1.61 | 45.63 |
| Higher | 4.24 | 4.06 | 4.10 | 3.07 | 58.57 |

  The Moderate group's stress is concentrated in the academic dimensions (its social score is no higher than the Lower group's), while the Higher group is elevated across academic, financial and social dimensions. This is a pattern in this sample, not a causal explanation.
- **Alternative method:** Ward hierarchical clustering (K = 3) gave a silhouette of 0.122 (K-means: 0.145) and agreed only partly with K-means (ARI 0.497) and with the authors' labels (ARI 0.535). Group boundaries therefore depend on the algorithm, which supports treating the groups as segments of a continuum. We kept K-means.
- **Decision:** We keep the authors' three groups, named Lower, Moderate and Higher after each group's mean total score (33.1, 45.6, 58.6), as a descriptive segmentation. Reasons: it is reproducible, reasonably stable (mean ARI 0.77), more informative than two groups, and consistent with the source dataset. K = 2 scored higher on silhouette and stability but conveys less.
- **How we describe it:** The groups are convenient segments of a continuum, relative to this single-university sample. They are not clinical categories and not clearly separated natural clusters.

## 4. Demographics-only model (05_demographic_model.ipynb)

- **Question:** How well can gender, age group, marital status and stage group predict a respondent's stress group (Lower, Moderate, Higher)?
- **Design:** The four demographics are the only predictors. The 15 questionnaire items, the total score and the dimension scores are excluded on purpose: the stress group is computed from the items, so using them as predictors would be circular (target leakage) and would produce meaningless accuracy. Evaluation uses stratified 5-fold cross-validation (random_state = 42), with one-hot encoding fitted inside the pipeline so that each fold's test data stays unseen. Metrics are accuracy and macro-F1 (the average F1 of the three groups); the baseline always predicts the most common group (Moderate, 39.5%). Models use fixed settings and were not tuned, because the goal was an honest evaluation, not maximising accuracy.

| Model | Accuracy (mean, SD) | Macro-F1 (mean, SD) |
|---|---|---|
| Baseline (most frequent) | 0.395 (0.003) | 0.189 (0.001) |
| Logistic regression | 0.421 (0.044) | 0.419 (0.046) |
| Random forest | 0.446 (0.045) | 0.442 (0.044) |
| Logistic regression, gender only | 0.415 (0.027) | 0.337 (0.021) |

- **Reading the results:** The models beat the baseline by about 2.6 to 5.1 percentage points of accuracy, which is comparable to the fold-to-fold variation (SD about 0.03 to 0.05), so the signal is weak. Macro-F1 looks like a larger gain mainly because the baseline predicts a single group. Gender alone achieves almost the same accuracy as all four demographics, consistent with the EDA (section 2 and section 6 of `eda_findings.md`). The random forest's small edge over logistic regression is within the fold variation, so we do not claim one model is better.
- **Where the logistic regression fails** (cross-validated predictions, rows = actual group):

| Actual \ Predicted | Lower | Moderate | Higher | Recall |
|---|---|---|---|---|
| Lower | 77 | 56 | 26 | 0.484 |
| Moderate | 53 | 116 | 72 | 0.481 |
| Higher | 43 | 103 | 64 | 0.305 |

  The model finds only about 31% of Higher-stress respondents (precision 0.395); for 103 of the 210 it predicts Moderate. A tool built on it would miss roughly seven in ten of the respondents with the highest stress.
- **Conclusion and decision:** Demographic information alone is a weak predictor of stress group in this sample. We therefore do not use this model in the application. Instead, the demographic differences found in the EDA are presented as group averages for planning support, not as predictions about individual students.
- **Limitations:** One university sample, four categorical predictors, and fixed model settings. Better predictors (for example sleep hours or workload) are not in this dataset and are a possible future improvement.

## 5. Data characteristics and limitations

- Responses are **self-reported** and **not a clinical assessment**; nothing here diagnoses stress or any condition.
- The sample comes from **one university** (University of Anbar, Iraq), so results and percentile norms may not generalize to other institutions, cultures, or languages.
- There is **no external clinical anchor** (such as PSS-10, GAD-7, or academic GPA) in the dataset, so group boundaries reflect internal cohort distributions rather than clinically validated severity cutoffs.
- The gender split is uneven (368 female, 242 male), and some subgroups (married, postgraduate, older students) are small.
- `Stress_Class` was produced by K-means clustering by the dataset authors on the same 15 items; in the deployed app, matching a user's 15 answers to the nearest centroid is a deterministic distance lookup rather than a predictive machine learning forecast.

## 6. Ethics and responsible use

- The questionnaire states that participation was voluntary, responses are confidential, and no personally identifiable information was collected.
- We use the data under the dataset's licence and credit the contributors above.
- **Privacy by design:** The deployed application never loads the raw survey spreadsheet (`Raw_dataset.xlsx`), relying exclusively on pre-aggregated summary files (`models/reference.json` and `models/insights.json`). User answers entered into the Student Self-Check are processed in session memory only, never stored or logged, and displayed alongside a prominent non-clinical disclaimer and campus support guidance.