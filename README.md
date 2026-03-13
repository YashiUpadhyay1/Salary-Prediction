# 📈 Employee Salary Prediction & Analytics Dashboard

An end-to-end Machine Learning web application that predicts employee salaries based on years of experience and performance ratings. This project bridges the gap between raw data analysis and a functional business tool.

## 🚀 Key Features
- **Real-Time Prediction:** Leverages a Linear Regression model to estimate salaries instantly.
- **Interactive Analytics:** A dedicated dashboard using **Plotly Express** to visualize organizational trends.
- **Modern UI:** Built with **Streamlit** featuring a responsive wide-layout design (Updated with 2026 syntax).
- **Statistical Depth:** Includes Bar, Box, and Violin plots to analyze salary density and departmental averages.

## 🛠️ Tech Stack
- **Language:** Python
- **Machine Learning:** Scikit-Learn (Linear Regression)
- **Data Handling:** Pandas, NumPy
- **Visualizations:** Plotly, Seaborn, Matplotlib
- **Web Framework:** Streamlit
- **Model Deployment:** Joblib (Serialization)

## 📂 Project Structure
- `app.py`: The main frontend script containing UI and inference logic.
- `Analysis_Modelling.ipynb`: Jupyter Notebook with the full EDA, data cleaning, and model training process.
- `linearmodel.pkl`: The serialized machine learning model ready for production.
- `Employees.xlsx`: The employee dataset containing 680+ records.

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YashiUpadhyay1/Salary-Prediction.git](https://github.com/YashiUpadhyay1/Salary-Prediction.git)
2. **Navigate to the project directory:**

    ```bash
    cd Salary-Prediction
3. **Install dependencies:**
**(Ensure you have Python installed)**

    ```bash
    pip install streamlit pandas numpy scikit-learn plotly joblib openpyxl
4. **Launch the Application:**

    ```bash
    streamlit run app.py