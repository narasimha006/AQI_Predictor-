# AQI-Predictor 
An end-to-end Air Quality Index (AQI) prediction project using historical meteorological data. This project collects, processes, and trains various Machine Learning models to accurately predict PM 2.5 levels.

## Features
- **Data Scraping & Extraction:** Automatically gathers historical air quality and meteorological data.
- **Data Combination:** Merges individual monthly records into a comprehensive unified dataset (`Real_Combine.csv`).
- **Comprehensive Modeling:** Implements and compares multiple Machine Learning algorithms to find the best fit.
- **Automated Pipeline:** A single script (`run_all.py`) to execute data processing and model training sequentially.

## Tech Stack
- **Language:** Python 3.x
- **Data Processing:** Pandas, NumPy, BeautifulSoup4
- **Machine Learning:** Scikit-Learn, XGBoost, Keras/TensorFlow (for ANN)
- **Data Visualization:** Matplotlib, Seaborn

## Models Implemented
The following models have been trained and evaluated using GridSearchCV / RandomizedSearchCV for hyperparameter tuning:
1. Linear Regression
2. Lasso Regression
3. Decision Tree Regressor
4. Random Forest Regressor
5. XGBoost Regressor
6. K-Nearest Neighbors (KNN) Regressor
7. Artificial Neural Network (ANN)

## Project Structure
- `Data/`: Contains raw HTML files, individual AQI CSVs, and the final combined `Real_Combine.csv`.
- `Extract_combine.py`: Script to extract data from HTML files, process it, and combine it into a single dataset.
- `run_all.py`: Master script that runs the data extraction followed by all Jupyter Notebook model trainings sequentially.
- `Plot_AQI.py`: Utility script for data visualization.
- `*.ipynb`: Individual Jupyter Notebooks for training and evaluating each respective model.

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/AQI-Predictor.git
   cd AQI-Predictor
   ```

2. **Create and activate a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: ensure you have libraries like pandas, scikit-learn, xgboost, tensorflow, beautifulsoup4, and jupyter installed).*

4. **Run the entire pipeline:**
   This will extract the data and train all models, saving the trained models as `.pkl` files.
   ```bash
   # On Windows (sets encoding to prevent emoji printing errors)
   $env:PYTHONIOENCODING="utf-8"; python run_all.py
   ```

## License
This project is open-source and available under standard open source licensing.