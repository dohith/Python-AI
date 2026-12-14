
# Week 2 - Mathematics & Statistics for Machine Learning

## Project Title
Study-time Statistics

## Objective
To understand and implement mathematical and statistical
concepts used in machine learning.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib

## Dataset
Study hours:
[1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]

Quiz marks:
[42, 48, 55, 62, 68, 74, 81, 88]

Data provenance:
Self-created synthetic sample using the values
suggested in the Week 2 assignment.

## Implementation
1. Mean and median
2. Population and sample variance
3. Standard deviation
4. Dot product
5. Covariance and correlation
6. Outlier analysis
7. Constant vector testing
8. Gradient descent comparison

## Variance Convention
Population variance uses ddof=0.
Sample variance uses ddof=1.

## Gradient Descent
Learning rates:
- 0.01
- 0.1

Iterations: 500

## Outlier Observation
Replacing 5.0 with 25.0 significantly increases
the mean and variance, while the median remains
unchanged.

## Correlation Observation
The study hours and quiz marks show a strong
positive correlation. Correlation does not
establish causation.

## Execution Instructions

Install dependencies:

pip install numpy pandas matplotlib

Run:

python study_time_analysis.py

## Output Files
- outputs.txt
- loss_comparison.png

## Conclusion
The project demonstrates statistical calculations,
vector operations, outlier analysis and gradient
descent using Python.
