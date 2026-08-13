# Predictive Maintenance Failure Predictor

## Submission checklist

- [X] Project name
- [X] Team member(s)
- [X] What you built
- [X] Problem or idea explored
- [X] Challenge concepts used
- [X] Project files and code (confirm all listed files are pushed to the public repository)
- [X] Prompt log
- [X] Initial plan (pseudocode, flowchart, or both)
- [X] Testing and validation performed
- [X] Limitations identified
- [X] How you addressed those limitations
- [X] Coolest or most useful thing the AI helped with
- [X] Key lessons learned
- [X] Everyone on the team can explain every part of the code

## Team member(s)

**Sayed Nasser Amin Ali Jawad Sharaf**
**Mohamed Hussam Kamal Zainuddin**

## What you built

I built a machine-learning predictive maintenance project that predicts whether a machine will fail from its operating conditions. The final model is a Decision Tree classifier, and the trained model is saved so it can be used by a Streamlit application to let a user enter machine conditions and receive a **No Failure (0)** or **Failure (1)** prediction.

## Problem or idea explored

Unexpected machine failures can cause downtime and unnecessary maintenance costs. I explored whether machine operating data such as **air temperature, process temperature, rotational speed, torque, tool wear, and machine type** can be used to predict a failure before it happens and support predictive maintenance decisions.

## Challenge concepts used

- [X] Machine learning — trained and compared classification models to predict the `Target` column, where `0 = No Failure` and `1 = Failure`.
- [ ] Sentiment analysis — not used in this project.
- [ ] APIs (Application Programming Interfaces) — not used in this project.
- [ ] Web scraping — not used in this project.

## Project files and code

- `predictive_maintenance.csv` — the original predictive maintenance dataset.
- `predictive_maintenance_cleaned.csv` — cleaned copy of the dataset. The original file is kept unchanged.
- `predictive_maintenance.ipynb` — contains data inspection, cleaning, feature preparation, model training, comparison, evaluation, feature importance, and model saving.
- `decision_tree_model.pkl` — saved final Decision Tree model.
- `model_columns.pkl` — saved feature column names and their exact order for deployment.
- `app.py` — Streamlit application that loads the saved model and takes user input for a prediction.
- `requirements.txt` — Python packages required to run the project.
- `README.md` — project documentation.

### How to run the project

1. Clone or download this repository.
2. Make sure Python is installed.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Make sure `decision_tree_model.pkl` and `model_columns.pkl` are in the same project folder as `app.py`.
5. Start the Streamlit application:

```bash
python -m streamlit run app.py
```

No API key is required.

## Prompt log

**Model used:** `Big Pickle`

> Note: The entries below summarize the main OpenCode requests used during the build. If you saved the exact original wording, replace the summaries with the exact prompts before submission.

| # | Prompt                                                                                                            | What came back                                                                                                      | What you changed                                                                                                                         |
| - | ----------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | Inspect and clean the predictive maintenance dataset without changing the original CSV.                           | Code to inspect shape, columns, data types, missing values, and duplicates, then save a cleaned copy.               | The checks showed 10,000 rows, no missing values, and no duplicate rows, so no unnecessary cleaning was added.                           |
| 2 | Prepare the data for machine learning and predict machine failure.                                                | Code defining`Target` as `y`, removing identifiers and `Failure Type`, and one-hot encoding machine `Type`. | `Failure Type` was removed to avoid data leakage, and `Type` became `Type_H`, `Type_L`, and `Type_M`.                          |
| 3 | Split the data and train a simple classification model.                                                           | An 80/20 stratified train-test split and a Decision Tree classifier.                                                | `random_state=42` was kept for reproducibility and `stratify=y` was used because failures are rare.                                  |
| 4 | Evaluate the model and check more than accuracy.                                                                  | Accuracy, confusion matrix, precision, recall, F1-score, and classification report.                                 | Recall for the failure class was treated as an important metric because missing a real failure is costly.                                |
| 5 | Try to improve the model for the imbalanced failure class.                                                        | A balanced Decision Tree and a balanced Random Forest were tested and compared with the original tree.              | The original Decision Tree was kept because its failure recall (0.68) was higher than the balanced tree (0.60) and Random Forest (0.65). |
| 6 | Save the final model and the exact feature columns for a Streamlit app.                                           | Joblib code that saves`decision_tree_model.pkl` and `model_columns.pkl`.                                        | The saved column list is used so deployment inputs stay in the same order as training.                                                   |
| 7 | Continue from the existing project, create the Streamlit app and requirements file, and do not retrain the model. | A Streamlit deployment workflow using the already-saved model and feature columns.                                  | The app is kept simple and uses the same input features as the trained model.                                                            |

## Initial plan

```text
1. Load the predictive maintenance dataset.
2. Inspect its rows, columns, data types, missing values, and duplicates.
3. Create a cleaned copy without modifying the original dataset.
4. Define Target as the prediction output:
      0 = No Failure
      1 = Failure
5. Remove identifier columns and remove Failure Type to avoid data leakage.
6. Convert machine Type into numeric one-hot encoded columns.
7. Split the data into 80% training and 20% testing data using stratification.
8. Train a Decision Tree classifier.
9. Evaluate accuracy, confusion matrix, precision, recall, and F1-score.
10. Test approaches for the imbalanced failure class.
11. Compare the original Decision Tree, balanced Decision Tree, and Random Forest.
12. Select the final model based on the results.
13. Check feature importance.
14. Save the trained model and exact feature-column order with joblib.
15. Use the saved files in a Streamlit application for user predictions.
16. Test the application with different inputs.
```

### How the build changed from the plan

The balanced Decision Tree was expected to help the minority failure class, but its failure recall dropped from about **0.68 to 0.60**. A balanced Random Forest was also tested and reached about **0.65 recall**. Because neither alternative improved failure recall, the original Decision Tree was kept as the final model.

## Testing and validation performed

The dataset was first checked for basic data-quality problems. It contained **10,000 rows and 10 columns**, with **no missing values and no duplicate rows**. A cleaned copy was saved and reloaded to verify that its shape remained `(10000, 10)`.

The prepared data was split using an **80/20 stratified train-test split**, producing 8,000 training rows and 2,000 test rows. Stratification helped preserve the rare failure class, since the full dataset contains **9,661 non-failures and 339 failures**.

Three models/configurations were compared:

| Model                  | Accuracy | Failure Recall | Failure F1 |
| ---------------------- | -------: | -------------: | ---------: |
| Original Decision Tree |   97.85% |           0.68 |       0.68 |
| Balanced Decision Tree |   97.95% |           0.60 |       0.67 |
| Balanced Random Forest |   97.85% |           0.65 |       0.67 |

For the selected original Decision Tree, the confusion matrix was:

```text
[[1911, 21],
 [  22, 46]]
```

This means the model correctly detected 46 failures but missed 22 failures in the test set. The final saved model and feature-column list were also generated successfully with `joblib`.

## Limitations identified

1. **The target is highly imbalanced.** Only 339 out of 10,000 records are failures, so a model can achieve high accuracy while still missing real failures.
2. **The test set contains only 68 actual failures.** Small changes in predictions can noticeably change failure recall, so differences between models should be interpreted carefully.
3. **The final model still misses failures.** Its failure recall is about 0.68, meaning it does not catch every machine that fails.
4. **Balancing the model did not automatically improve recall.** The balanced Decision Tree had lower failure recall than the original model.
5. **The model depends on the exact training features and column order.** A deployment app must prepare its input exactly as the training data was prepared.
6. **The model was trained and validated only on the provided dataset.** Performance on different machines or operating environments is not established by this project.

## How you addressed those limitations

1. The train-test split used `stratify=y` so the failure/non-failure ratio was preserved in both sets.
2. The project did not rely only on accuracy. Precision, recall, F1-score, the classification report, and the confusion matrix were also checked.
3. A Decision Tree with `class_weight="balanced"` was tested, but its failure recall fell to about 0.60, so it was not selected just because it was labelled "balanced."
4. A balanced Random Forest with 100 trees was also tested. It reached about 0.65 failure recall, still below the original Decision Tree's 0.68.
5. The original Decision Tree was therefore retained as the final model based on the tested results.
6. `Failure Type` was removed from the input features because it would reveal the outcome and cause data leakage.
7. The exact trained feature columns and order were saved in `model_columns.pkl` so the Streamlit app can build inputs in the same format as the model expects.
8. Further improvement, such as tuning model depth or changing the probability threshold, was left as future work because the project had a limited build time.

## Coolest or most useful thing the AI helped with

The most useful part was helping connect the machine-learning notebook to deployment. Instead of retraining the model whenever the application runs, the agent helped save the trained Decision Tree and the exact feature-column order with `joblib`. This made it possible for a Streamlit app to load the finished model directly and prepare user input in the same format used during training.

## Key lessons learned

The biggest lesson was that **high accuracy does not automatically mean a useful model**. Because failures make up only about 3% of the data, the 97.85% accuracy looked very strong, but failure recall showed that the model still missed some actual failures.

I also learned that trying a common fix does not guarantee a better result. Using `class_weight="balanced"` improved some measurements but reduced failure recall in this case, so model changes still need to be tested instead of assumed to be better.

With another three hours, I would spend more time improving failure recall by tuning the Decision Tree, testing probability thresholds, and comparing additional models using cross-validation. I would also add more validation cases to the Streamlit application.

Working with a coding agent also taught me to give clear, step-by-step instructions, tell it what files already exist, prevent it from repeating completed work, and always test the code it generates instead of assuming it is correct.
