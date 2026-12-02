# EDA Findings (03_eda.ipynb)

All results are from the 610 respondents in the University of Anbar stress survey (Mendeley Data, DOI 10.17632/428whwsk6c.2). Bivariate group comparisons use non-parametric tests (Mann-Whitney U for two groups, Kruskal-Wallis for three or more), which do not assume normally distributed scores. Because five scores are tested per grouping variable, we use a stricter cutoff of 0.01 (0.05 / 5, Bonferroni) when judging bivariate significance. Results show associations in self-reported data, not causes.

## 1. Stress groups

The dataset authors' K-means `Stress_Class` labels (0, 1, 2) are not in severity order. We named them by each cluster's mean total score (our labelling, not the dataset's):

| Our name | Original label | n | Mean total score | Range |
|---|---|---|---|---|
| Lower | 2 | 159 | 33.1 | 16-47 |
| Moderate | 0 | 241 | 45.6 | 34-55 |
| Higher | 1 | 210 | 58.6 | 48-75 |

The ranges overlap, so the groups are not simple score cutoffs and are relative to this sample.

## 2. Gender (strongest pattern)

| Score | Female | Male | p (Mann-Whitney) |
|---|---|---|---|
| Total | 49.43 | 42.84 | 6.1e-12 |
| Exam and sleep strain | 3.80 | 3.11 | 7.7e-17 |
| Study difficulty | 3.60 | 3.17 | 7.2e-09 |
| Financial | 3.14 | 3.08 | 0.63 (not significant) |
| Social | 2.24 | 1.98 | 0.0013 |

- Female respondents scored higher on every dimension except financial stress.
- Gender and stress group are associated: chi-square = 57.86, df = 2, p = 2.7e-13, Cramer's V = 0.31 (medium).
- 15.2% of females and 42.6% of males are in the Lower group; 41.0% of females and 24.4% of males are in the Higher group.

## 3. Age group

- Total stress does not differ by age group (17-20, 21-22, 23-25, 26+; p = 0.446).
- Financial stress does (p = 0.006): 2.82, 3.23, 3.20, 3.40 across the four groups. The 26+ group has only 54 respondents.
- Other dimensions show no significant difference.

## 4. Stage of study (Stages 1-4; 7 postgraduates excluded as too few)

- Total score: not significant (p = 0.070).
- Exam and sleep strain differs (p = 0.008): 3.23, 3.46, 3.67, 3.57 for Stages 1-4.
- Study difficulty is borderline (p = 0.047) and does not pass the 0.01 cutoff.
- **Stratified confounding check:** within each gender the stage difference in exam and sleep strain is not significant (females p = 0.110, males p = 0.077), although Stage 1 is lowest in both. Because subgroup cell sizes are small, we followed up with multivariable regression (see Section 6).

## 5. Marital status

- Total score: married 47.97 vs single 46.68; within gender, p = 0.851 (female) and p = 0.423 (male).
- Financial score: married 3.44 vs single 3.08; within gender, p = 0.078 (female) and p = 0.360 (male). Only 13 married males exist, so stratified tests lack statistical power.

## 6. Multivariable regression and engineered domain indicators

To control for confounding variables simultaneously without slicing the data into small cells, we estimated heteroskedasticity-robust (HC3) OLS regressions across undergraduate stages (n = 603) predicting each stress score from gender, age group, stage group, and marital status together:

| Outcome | Adjusted R² | F-test p-value | Significant independent effects (p < 0.05) |
|---|---|---|---|
| Total score | 0.081 | 7.40e-10 | Male: -6.58 points vs. Female (p < 0.0001) |
| Exam and sleep strain | 0.133 | 2.24e-15 | Male: -0.68 vs. Female (p < 0.0001); Stage 3: +0.28 vs. Stage 1 (p = 0.037) |
| Study difficulty | 0.060 | 3.35e-07 | Male: -0.44 vs. Female (p < 0.0001) |
| Financial stress | 0.012 | 0.057 | Age 21-22 (+0.44, p = 0.006), 23-25 (+0.42, p = 0.013), 26+ (+0.54, p = 0.023) vs. 17-20 |
| Social stress | 0.006 | 0.148 | Male: -0.27 vs. Female (p = 0.003) |

- **Confounding resolved:** Once age is controlled in multivariable regression, marital status has no statistically significant effect on financial stress or total stress (p > 0.10), confirming that age confounded the bivariate marital difference.
- **Variance explained:** Demographics explain at most 13.3% of variance in exam/sleep strain and 8.1% in total stress, mathematically explaining why demographics alone cannot reliably classify individual students in `05_demographic_model.ipynb`.

### Engineered diagnostic indicators by stress group

| Stress group | Mean cross-domain dispersion (SD) | Mean high-severity items (>= 4 of 5) | Primary dominant stressor (% of group) |
|---|---|---|---|
| Lower | 0.81 | 2.17 / 15 | Financial (34.6%), Study difficulty (33.3%) |
| Moderate | 1.22 | 5.76 / 15 | Exam and sleep strain (51.9%) |
| Higher | 0.87 | 9.82 / 15 | Exam and sleep (39.0%), Financial (39.0%) |

- **Triage insight:** Students in the **Moderate** group exhibit the highest cross-domain dispersion (1.22), indicating targeted, single-domain strain (predominantly exams and sleep). In contrast, students in the **Higher** group show low dispersion (0.87) alongside nearly 10 high-severity items out of 15, reflecting generalized, multi-front strain across both academic and financial domains.

## 7. Implications for the next steps

- Gender is the strongest demographic signal for the demographics-only model (`05_demographic_model.ipynb`), while age group, stage, and marital status contribute minimal predictive power.
- Cohort comparisons in the Campus Insights and Self-Check tools are presented relative to this single-university sample, paired with non-clinical guidance.

## 8. Figures

- **Audit, Factor Structure & EDA (`01`–`03`):** `likert_distributions.png`, `item_correlation_heatmap.png`, `scree_plot.png`, `scores_by_gender.png`, `stress_group_by_gender.png`, `scores_by_age_and_stage.png`
- **Clustering & Predictive Modeling (`04`–`05`, see `methodology_and_ethics.md`):** `kmeans_k_selection.png`, `dimension_scores_by_stress_group.png`, `demographic_model_confusion_matrix.png`