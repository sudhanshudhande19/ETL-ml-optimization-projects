# ELiteTech Intern: Data Science Tasks

This repository contains the four tasks I completed for the ELiteTech Intern Data Science internship.

## Projects

| Task | Project | Type | Notebook |
|------|---------|------|----------|
| 1 | Data Pipeline (ETL) | Data Preprocessing | `Task1_Data_Pipeline.ipynb` |
| 2 | Handwritten Digit Classification | Neural Network | `Task2_Neural_Network.ipynb` |
| 3 | House Price Prediction | Machine Learning + Flask App | `Task3_House_Price_API.ipynb` |
| 4 | Bakery Profit Optimization | Linear Programming | `Task4_Optimization.ipynb` |

## Task 1: Data Pipeline (ETL)

**Goal:** Turn messy employee data into clean, model-ready data.

- **Extract:** Read the raw CSV file
- **Transform:** Remove duplicates, fix text, cap outliers, fill missing values, scale and encode
- **Load:** Save the clean data to `employee_clean.csv`

**Result:** 315 raw rows became 300 clean rows with no missing values.

## Task 2: Handwritten Digit Classification

**Goal:** Recognise handwritten digits (0 to 9).

- Uses the scikit-learn digits dataset (1,797 images, 8×8 pixels)
- Neural network (`MLPClassifier`) with hidden layers of 64 and 32 neurons
- Includes a loss curve, confusion matrix and examples of wrong predictions

**Result:** 97.8% test accuracy.

## Task 3: House Price Prediction

**Goal:** Predict house prices from area, bedrooms, bathrooms, house age and location.

- Compares Linear Regression and Random Forest
- Saves the best model as `house_model.pkl`
- Creates `app.py`, a Flask app with a web form and a `/predict` API

**Result:** Linear Regression performed best (R² = 0.98, average error about ₹3.6 lakh).

To run the app, first run the notebook, then:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

Example API request body for `POST /predict`:

```json
{"area_sqft": 1500, "bedrooms": 3, "bathrooms": 2, "house_age": 10, "location": "suburb"}
```

## Task 4: Bakery Profit Optimization

**Goal:** Find how many cakes, cookie boxes and breads to make each day for maximum profit, with limited flour, sugar, labour and oven time.

- Solved with `linprog` from SciPy
- Identifies the resources that limit profit
- Tests how more sugar changes the profit

**Result:** Maximum profit is about ₹12,306 per day (₹12,040 after rounding down to whole items).

## Tools Used

Python, Jupyter Notebook, NumPy, Pandas, Matplotlib, Scikit-learn, SciPy, Flask, Joblib

## How to Run

```bash
pip install numpy pandas matplotlib scikit-learn scipy flask joblib notebook
jupyter notebook
```

Open any notebook and run all cells from top to bottom.

## Note

The datasets in Task 1 and Task 3 are generated in the notebooks for practice. They are not real-world data.

## Author

**Sudhanshu Dhande**
B.Tech in Artificial Intelligence
GitHub: [sudhanshudhande19](https://github.com/sudhanshudhande19)