
import numpy as np

hours = np.array([1, 2, 3, 4, 5], dtype=float)
scores = np.array([40, 52, 63, 72, 88], dtype=float)

print("STATISTICS WORKSHOP")

print("Mean:", hours.mean())
print("Median:", np.median(hours))
print("Population variance:", hours.var())
print("Sample variance:", hours.var(ddof=1))
print("Population standard deviation:", hours.std())
print("Sample standard deviation:", hours.std(ddof=1))

print("\nCOVARIANCE AND CORRELATION")

print("Covariance:", np.cov(hours, scores, ddof=0)[0, 1])
print("Correlation:", np.corrcoef(hours, scores)[0, 1])

print("\nOUTLIER ANALYSIS")

with_outlier = hours.copy()
with_outlier[-1] = 25

print("Original mean:", hours.mean())
print("Outlier mean:", with_outlier.mean())
print("Original median:", np.median(hours))
print("Outlier median:", np.median(with_outlier))
print("Original variance:", hours.var())
print("Outlier variance:", with_outlier.var())
