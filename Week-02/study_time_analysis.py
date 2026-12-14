
import numpy as np

# Study hours and corresponding scores from the Week 2 workshop
hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 25.0], dtype=float)
scores = np.array([42, 48, 55, 62, 68, 74, 81, 88], dtype=float)

# Descriptive statistics
print("Mean study hours:", hours.mean())
print("Median study hours:", np.median(hours))
print("Population variance:", hours.var())
print("Sample variance:", hours.var(ddof=1))
print("Population standard deviation:", hours.std())
print("Sample standard deviation:", hours.std(ddof=1))

# Relationship between study hours and scores
print("Dot product:", np.dot(hours, scores))
print("Covariance:", np.cov(hours, scores, ddof=0)[0, 1])
print("Correlation:", np.corrcoef(hours, scores)[0, 1])

# Outlier experiment
hours_with_outlier = hours.copy()
hours_with_outlier[-1] = 25

print("\nOutlier experiment")
print("Original mean:", hours.mean())
print("New mean:", hours_with_outlier.mean())
print("Original median:", np.median(hours))
print("New median:", np.median(hours_with_outlier))
