# AI Exploratory Data Analysis Report

## Dataset Overview

- **Rows:** 150
- **Columns:** 6
- **Memory Usage:** 9.11 KB

### Numerical Columns

- Id
- SepalLengthCm
- SepalWidthCm
- PetalLengthCm
- PetalWidthCm

### Categorical Columns

- Species

---

## Data Quality Report

**Duplicate Rows:** 0

### Missing Values

- Id: 0
- SepalLengthCm: 0
- SepalWidthCm: 0
- PetalLengthCm: 0
- PetalWidthCm: 0
- Species: 0

### Outliers

- SepalLengthCm: 0
- SepalWidthCm: 4
- PetalLengthCm: 0
- PetalWidthCm: 0

**Quality Score:** 100.0%

---

## Statistical Summary

### SepalLengthCm

- Mean: 5.84
- Median: 5.80
- Minimum: 4.30
- Maximum: 7.90
- Variance: 0.69
- Standard Deviation: 0.83
- Skewness: 0.31
- Kurtosis: -0.55

### SepalWidthCm

- Mean: 3.05
- Median: 3.00
- Minimum: 2.00
- Maximum: 4.40
- Variance: 0.19
- Standard Deviation: 0.43
- Skewness: 0.33
- Kurtosis: 0.29

### PetalLengthCm

- Mean: 3.76
- Median: 4.35
- Minimum: 1.00
- Maximum: 6.90
- Variance: 3.11
- Standard Deviation: 1.76
- Skewness: -0.27
- Kurtosis: -1.40

### PetalWidthCm

- Mean: 1.20
- Median: 1.30
- Minimum: 0.10
- Maximum: 2.50
- Variance: 0.58
- Standard Deviation: 0.76
- Skewness: -0.10
- Kurtosis: -1.34


---

## Generated Visualizations


### Id_boxplot.png

<img src="Id_boxplot.png" width="700">

<br><br>


### Id_histogram.png

<img src="Id_histogram.png" width="700">

<br><br>


### PassengerId_boxplot.png

<img src="PassengerId_boxplot.png" width="700">

<br><br>


### PassengerId_histogram.png

<img src="PassengerId_histogram.png" width="700">

<br><br>


### PetalLengthCm_boxplot.png

<img src="PetalLengthCm_boxplot.png" width="700">

<br><br>


### PetalLengthCm_histogram.png

<img src="PetalLengthCm_histogram.png" width="700">

<br><br>


### PetalWidthCm_boxplot.png

<img src="PetalWidthCm_boxplot.png" width="700">

<br><br>


### PetalWidthCm_histogram.png

<img src="PetalWidthCm_histogram.png" width="700">

<br><br>


### SepalLengthCm_boxplot.png

<img src="SepalLengthCm_boxplot.png" width="700">

<br><br>


### SepalLengthCm_histogram.png

<img src="SepalLengthCm_histogram.png" width="700">

<br><br>


### SepalWidthCm_boxplot.png

<img src="SepalWidthCm_boxplot.png" width="700">

<br><br>


### SepalWidthCm_histogram.png

<img src="SepalWidthCm_histogram.png" width="700">

<br><br>


### Survived_boxplot.png

<img src="Survived_boxplot.png" width="700">

<br><br>


### Survived_histogram.png

<img src="Survived_histogram.png" width="700">

<br><br>


### correlation_heatmap.png

<img src="correlation_heatmap.png" width="700">

<br><br>


---

## AI Generated Insights

### Report on Iris Dataset

#### 1. Executive Summary

This dataset contains information about iris flowers, including their sepal length, sepal width, petal length, petal width, and species. The dataset has a total of 150 entries with six columns: `Id`, `SepalLengthCm`, `SepalWidthCm`, `PetalLengthCm`, `PetalWidthCm`, and `Species`. After thorough analysis, no missing or duplicate rows were found, indicating the data is clean. The dataset shows strong correlations between various features, particularly petal length and width with sepal length and width.

#### 2. Data Quality Assessment

- **Missing Values:** No missing values are present in any of the columns.
- **Duplicate Rows:** There are no duplicate rows in the dataset.
- **Outliers:**
  - Outliers were detected in `SepalWidthCm` with four instances, indicating potential anomalies that might need further investigation.

#### 3. Statistical Findings

**Numeric Columns Summary:**

| Column         | Mean    | Median | Mode   | Min | Max | Variance | Std Dev |
|----------------|---------|--------|--------|-----|-----|----------|---------|
| SepalLengthCm  | 5.8433  | 5.800  | 5.0    | 4.3 | 7.9 | 0.6856   | 0.8281  |
| SepalWidthCm   | 3.0540  | 3.000  | 3.0    | 2.0 | 4.4 | 0.1880   | 0.4336  |
| PetalLengthCm  | 3.7587  | 4.350  | 1.5    | 1.0 | 6.9 | 3.1132   | 1.7644  |
| PetalWidthCm   | 1.1987  | 1.300  | 0.2    | 0.1 | 2.5 | 0.5824   | 0.7632  |

**Summary Statistics:**

- **SepalLengthCm:** Mean is slightly higher than the median, suggesting a slight right skewness.
- **SepalWidthCm:** Skewness and kurtosis indicate a relatively normal distribution with moderate tail behavior.
- **PetalLengthCm & PetalWidthCm:** Both have higher means compared to their medians, indicating a right-skewed distribution with high variance.

#### 4. Correlation Analysis

The correlation matrix shows strong positive correlations between features:

| Feature         | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm |
|-----------------|---------------|--------------|---------------|--------------|
| **SepalLengthCm**   | 1.000        | -0.109       | 0.872         | 0.818        |
| **SepalWidthCm**    | -0.109       | 1.000        | -0.421        | -0.357       |
| **PetalLengthCm**   | 0.872        | -0.421       | 1.000         | 0.963        |
| **PetalWidthCm**    | 0.818        | -0.357       | 0.963         | 1.000        |

The strong positive correlations suggest that features like `SepalLengthCm`, `PetalLengthCm`, and `PetalWidthCm` are highly related, which could affect the model's performance if not handled properly.

#### 5. Feature Engineering Suggestions

- **Feature Scaling:** Given the high variability in some features (e.g., PetalLengthCm), consider applying scaling techniques like MinMaxScaler or StandardScaler.
- **Dimensionality Reduction:** Principal Component Analysis (PCA) could be useful to reduce dimensionality while retaining most of the variance.

#### 6. Machine Learning Recommendations

- **Model Selection:** Given the strong correlations, models that can handle multicollinearity should be preferred, such as Ridge Regression or Lasso Regression.
- **Cross-Validation:** Use k-fold cross-validation to ensure robust model performance and avoid overfitting.
- **Classification Models:** For the `Species` prediction task, consider using decision trees, random forests, or support vector machines (SVMs) with appropriate parameter tuning.

#### 7. Final Conclusion

The Iris dataset is well-prepared without any missing values or duplicates. The strong correlations between features suggest that they are highly interrelated. To effectively leverage this data for machine learning tasks:

- **Feature Engineering** should focus on scaling and potentially reducing dimensionality.
- **Model Selection** should consider algorithms robust to multicollinearity and use techniques like cross-validation to ensure the model's generalizability.

By following these recommendations, we can build a reliable predictive model for classifying iris flower species based on their morphological features.

---

## End of Report
