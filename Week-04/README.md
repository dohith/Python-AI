\# Week-04: Evaluation and Decision Tree Classification



\## Project Overview



This project explores how to evaluate machine learning models using decision tree classification. It compares different tree depths, uses cross-validation to select model settings, and evaluates the selected model on unseen test data.



\## Objectives



\- Understand training, validation, and test data.

\- Compare shallow and deeper decision trees.

\- Use cross-validation to evaluate model performance.

\- Select model settings using GridSearchCV.

\- Evaluate classification using a confusion matrix and classification report.

\- Calculate regression evaluation metrics.

\- Write and run basic tests.



\## Dataset



The project uses the built-in Wine dataset from Scikit-learn.



\- Total samples: 178

\- Features: 13

\- Classes: 3

\- Development samples: 142

\- Test samples: 36



The dataset is loaded directly from Scikit-learn, so no external dataset download is required.



\## Project Structure



```text

Week-04/

│

├── walkthrough/

│   ├── lesson.py

│   ├── metrics\_workshop.py

│   └── tree\_depth.py

│

├── decision\_tree/

│   └── wine\_tree\_experiment.py

│

├── outputs/

│   ├── lesson\_output.txt

│   ├── metrics\_workshop\_output.txt

│   ├── tree\_depth\_output.txt

│   └── wine\_tree\_experiment\_output.txt

│

├── tests/

│   ├── run\_tests.py

│   └── test\_report.csv

│

├── PLAN.md

├── requirements.txt

└── README.md

```



\## Experiments



\### 1. Decision Tree Walkthrough



The Iris dataset is used to practise training a decision tree and evaluating its predictions using a confusion matrix and classification report.



\### 2. Tree Depth Comparison



The Wine dataset is used to compare decision trees with different maximum depths.



The experiment compares training and validation macro F1 scores for different tree depths.



\### 3. Independent Wine Classification Experiment



The independent experiment uses a stratified train-test split and cross-validation to compare model configurations.



The selected model is evaluated on the held-out test set using:



\- Confusion matrix

\- Accuracy

\- Precision

\- Recall

\- F1 score

\- Per-class classification report



The test set is kept separate from model tuning so that it provides an independent evaluation of the selected model.



\### 4. Regression Metrics Practice



A small numerical example is used to calculate:



\- Mean Absolute Error (MAE)

\- Root Mean Squared Error (RMSE)

\- R-squared score



\## Testing



The test script checks model predictions with valid input and verifies that invalid inputs are handled appropriately.



Test results are recorded in `tests/test\_report.csv` when the test script is run.



\## Installation



Install the required packages using:



```powershell

pip install -r requirements.txt

```



\## How to Run



Run the walkthrough scripts:



```powershell

python walkthrough/lesson.py

python walkthrough/metrics\_workshop.py

python walkthrough/tree\_depth.py

```



Run the independent experiment:



```powershell

python decision\_tree/wine\_tree\_experiment.py

```



Run the tests:



```powershell

python tests/run\_tests.py

```



\## Dependencies



\- Python

\- NumPy

\- Scikit-learn



\## Data Provenance



The Wine and Iris datasets are built-in datasets provided by Scikit-learn. They are loaded using the Scikit-learn dataset utilities.



\## Conclusion



This project demonstrates how decision tree depth can affect model performance and how cross-validation can help select model settings. It also demonstrates the importance of evaluating a final model on separate test data and using appropriate metrics to understand its performance.

