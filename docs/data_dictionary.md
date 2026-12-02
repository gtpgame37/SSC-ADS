# Data Dictionary

| Column | Meaning | Values |
|---|---|---|
| gender | Respondent gender | Male, Female |
| age | Age in years | 17 to 51 |
| age_group | Engineered age brackets | 17-20, 21-22, 23-25, 26+ |
| marital_status | Marital status | Single, Married |
| stage | Stage of study | Stage 1 to 4, Master student, PhD student |
| stage_group | Engineered grouping of stage | Stage 1 to 4, Postgraduate |
| Q1 | I feel nervous before or during exams | 1 = Never ... 5 = Always |
| Q2 | I find it difficult to fall asleep because of thinking about studying or examinations | 1 = Never ... 5 = Always |
| Q3 | I have trouble concentrating during lectures | 1 = Never ... 5 = Always |
| Q4 | My mind becomes distracted quickly when I start studying | 1 = Never ... 5 = Always |
| Q5 | I feel irritable or easily angered due to academic pressure | 1 = Never ... 5 = Always |
| Q6 | My mood changes noticeably during examination periods | 1 = Never ... 5 = Always |
| Q7 | I find the curriculum more difficult than I can comprehend | 1 = Never ... 5 = Always |
| Q8 | I feel helpless when coursework accumulates or when there are many university projects | 1 = Never ... 5 = Always |
| Q9 | Tuition fees or living costs represent a psychological burden for me | 1 = Never ... 5 = Always |
| Q10 | Financial pressures affect my concentration and academic performance | 1 = Never ... 5 = Always |
| Q11 | I feel isolated or lonely within the university environment | 1 = Never ... 5 = Always |
| Q12 | I find it difficult to build friendships or maintain positive relationships with classmates | 1 = Never ... 5 = Always |
| Q13 | I feel that my relationship with some professors causes me psychological stress | 1 = Never ... 5 = Always |
| Q14 | I feel sadness or a loss of motivation to continue studying (excluded from dimension means; included in total_score) | 1 = Never ... 5 = Always |
| Q15 | I experience insomnia or difficulty sleeping due to persistent thoughts about university matters | 1 = Never ... 5 = Always |
| total_score | Sum of Q1 to Q15 | 15 to 75 |
| exam_sleep_score | Mean of Q1, Q2, Q5, Q6, Q15 | 1.0 to 5.0 |
| study_difficulty_score | Mean of Q3, Q4, Q7, Q8 | 1.0 to 5.0 |
| financial_score | Mean of Q9, Q10 | 1.0 to 5.0 |
| social_score | Mean of Q11, Q12, Q13 | 1.0 to 5.0 |
| Stress_Class | K-means cluster label from the dataset authors | 0 (Moderate), 1 (Higher), 2 (Lower) |
| stress_group | Descriptive severity label mapped from Stress_Class | Lower, Moderate, Higher |
| stress_dispersion | Standard deviation across the 4 dimension scores (acute vs. generalized stress) | Continuous ($\ge 0$) |
| high_severity_count | Count of items rated 4 (Often) or 5 (Always) | 0 to 15 |
| dominant_stressor | Highest-scoring dimension for the respondent | exam_sleep, study_difficulty, financial, social |