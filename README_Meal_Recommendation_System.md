# Meal Recommendation System: Propositional Logic vs. Constraint Satisfaction (CSP)

## 1. Project Overview

The **Meal Recommendation System** compares two approaches for recommending meals that satisfy a user's requirements:

- **Propositional Logic:** checks meal records against the selected conditions.
- **Constraint Satisfaction Problem (CSP):** models the requirements as constraints and searches for meals that satisfy them.

The system compares the results returned by both approaches and records performance measures such as execution time, number of evaluations, and number of matching meals.

## 2. Project Objectives

- Recommend meals that satisfy user-defined requirements.
- Implement the recommendation process using Propositional Logic and CSP.
- Compare the two approaches using the same test scenarios and datasets.
- Evaluate correctness, execution time, and evaluation counts.
- Demonstrate predefined scenarios and allow users to enter custom requirements.

## 3. User Requirements and Constraints

The demo supports the following optional requirements:

| Requirement | Description |
|---|---|
| Maximum budget | Returns meals priced at or below the entered budget. The budget limit is inclusive. |
| Cuisine | Filters meals by the selected cuisine. |
| Meal time | Filters meals by Breakfast, Lunch, or Dinner. |
| Allergies | Excludes meals that match the entered allergy labels, according to the dataset's allergy information. |

Users can leave a field empty to skip that requirement. The custom demo accepts allergy names separated by commas.

**Dataset limitation:** meal-time and allergy labels are dataset-based classifications. They should be treated as approximate project data, not as medically verified allergen or food-safety advice.

## 4. Technologies and Requirements

- Python **3.10 or later**
- pandas
- matplotlib

The project uses Python's standard library for its core solver and experiment scripts. The notebook installs pandas and matplotlib for data handling and plotting.

### Install dependencies

Run this command in a terminal or notebook cell:

```bash
python -m pip install pandas matplotlib
```

In Google Colab, you can use:

```python
%pip install pandas matplotlib
```

## 5. Project Files

The project ZIP contains the Python source files, datasets, test/experiment files, and generated results. The main files used in the workflow are:

| File | Purpose |
|---|---|
| `demo.py` | Interactive demonstration. Offers predefined scenarios and custom user requirements, then compares both solvers. |
| `data.py` | Loads meal records from the CSV dataset. |
| `logic_solver.py` | Implements the Propositional Logic recommendation approach. |
| `csp_solver.py` | Implements the CSP recommendation approach. |
| `check_solvers.py` | Runs the solver correctness checks. |
| `run_experiments.py` | Runs the experiment scenarios on the available dataset sizes and records results. |
| `meals_100.csv` | Meal dataset containing 100 records. |
| `meals_1000.csv` | Meal dataset containing 1,000 records. |
| `meals_10000.csv` | Meal dataset containing 10,000 records. |
| `results.csv` | Generated experiment results. |
| `time_vs_dataset_size.png` | Generated graph comparing execution time across dataset sizes. |
| `evaluations_vs_dataset_size.png` | Generated graph comparing evaluation counts across dataset sizes. |
| `expected_results.json` | Expected results used by the experiment/correctness workflow, if included in the project archive. |

The ZIP may also include supporting data-preparation scripts, additional datasets, and test files.

## 6. Running the Project Locally

### Step 1: Extract the ZIP file

Extract the submitted project ZIP file and open a terminal in the folder that contains `demo.py`, `check_solvers.py`, and the CSV datasets.

### Step 2: Install dependencies

```bash
python -m pip install pandas matplotlib
```

### Step 3: Run the interactive demo

```bash
python demo.py
```

Choose one of the displayed options:

1. **T1 – Proposal example**
2. **T5 – Strict case**
3. **T6 – No-match case**
4. **Custom requirements**

For the custom option, enter any combination of maximum budget, cuisine, meal time, and allergies. Press Enter to skip a requirement.

### Step 4: Run solver tests

```bash
python check_solvers.py
```

The project notebook's recorded test run reports:

- `logic_solver`: 24/24 passed
- `csp_solver`: 24/24 passed

### Step 5: Run experiments

```bash
python run_experiments.py
```

The experiment script runs the defined test scenarios on the available dataset sizes and generates `results.csv` and the comparison graphs.

## 7. Running the Project in Google Colab

The submitted notebook is designed to run from top to bottom.

1. Open `Meal_Recommendation_System_Final.ipynb` in Google Colab.
2. Run the first upload cell and select the project ZIP file.
3. Allow the notebook to extract the ZIP and locate the project folder.
4. Run the dependency-installation cell.
5. Continue through the syntax check, solver tests, module-loading check, and experiment cells.
6. Review the correctness table, average metrics, full results, and graphs.
7. Run the interactive demo cell. Select a predefined scenario or enter custom requirements.
8. Run the predefined-scenarios cell to demonstrate T1, T5, and T6.

**Important:** when starting a fresh Colab runtime, run the notebook from the beginning and upload the project ZIP again when prompted. This ensures that the project files are available in the new runtime.

## 8. Predefined Demo Scenarios

The notebook demonstrates three predefined scenarios:

| Scenario | Requirements | Purpose |
|---|---|---|
| T1 – Proposal example | Maximum budget: 30; Cuisine: Italian; Meal time: Dinner; Allergy: Nuts | Demonstrates filtering with several requirements. |
| T5 – Strict case | Maximum budget: 15; Cuisine: Diner; Meal time: Breakfast; Allergies: Nuts and Dairy | Tests a more restrictive combination of requirements. |
| T6 – No-match case | Maximum budget: 0 | Demonstrates the case where no meals satisfy the requirements. |

The notebook also demonstrates custom input. The recorded example uses a maximum budget of 22 SAR, Lunch, and Nuts as an allergy input.

## 9. Evaluation Metrics

The project compares the two solvers using:

- **Correctness:** whether the solver's result matches the expected result for a test.
- **Execution time (ms):** the measured time taken by the solver.
- **Evaluations:** the number of checks/evaluations reported by the solver.
- **Matches:** the number of meals returned for the scenario.

The evaluation count is implementation-dependent. The two solvers may count internal work differently, so evaluation counts should be interpreted according to each solver's implementation.

## 10. Recorded Notebook Test Results

The submitted notebook's saved output reports:

| Check | Recorded result |
|---|---:|
| Python syntax check | 9 Python files passed compilation |
| Propositional Logic tests | 24/24 passed |
| CSP tests | 24/24 passed |
| Experiment records | 48 |
| Experiment correctness | All recorded results marked correct |
| Demo scenarios | T1, T5, and T6 returned matching meal sets from both solvers |

The experiment output also reports that `sample_meals.csv` was not found and that the sample test was skipped. The remaining displayed experiment scenarios continued to run.

These are the results recorded in the submitted notebook; they may vary slightly when execution times are measured again on another machine or runtime.

## 11. Dataset Notes and Limitations

The project dataset is based on restaurant-menu data. The project data was prepared for the recommendation experiments, including filtering invalid or out-of-range prices, removing duplicate records, and simplifying cuisine labels where needed.

The dataset is intended for an academic demonstration of constraint-based meal filtering. It does not provide a clinically validated assessment of ingredients, allergens, or nutritional suitability. Users with food allergies should verify ingredients directly with the restaurant or food provider.

## 12. Limitations

- Recommendations depend on the completeness and accuracy of the available dataset.
- Allergy and meal-time labels may be approximate.
- The system filters the available meal records; it does not independently verify restaurant menus.
- Execution time depends on the computer or runtime environment.
- Evaluation counts may not represent exactly the same type of internal operation in both implementations.

## 13. Conclusion

This project implements and compares Propositional Logic and CSP for meal recommendation under user-defined constraints. The demo illustrates how both approaches handle ordinary, restrictive, and no-match cases. The experiments provide a basis for comparing correctness, execution time, and evaluation counts across different dataset sizes.
