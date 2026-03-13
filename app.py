import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
# Page settings
st.set_page_config(
    page_title="Salary Insights Pro",
    layout="wide"
)
#    Load Data & Model 
@st.cache_data
def load_data():
    df = pd.read_excel("Employees.xlsx")
    df["Annual Salary"] = df["Annual Salary"].astype(int)
    return df
try:
    data = load_data()
    model = joblib.load("linearmodel.pkl")
except Exception as e:
    st.error(f"Error loading files: {e}. Make sure 'Employees.xlsx' and 'linearmodel.pkl' exist.")
    st.stop()
#  Sidebar 
st.sidebar.header(" Predict Salary")
years = st.sidebar.slider("Years of Experience", 0, 30, 5)
jobrate = st.sidebar.slider("Job Performance Rating", 1.0, 5.0, 3.0, 0.5)
predict_btn = st.sidebar.button("Generate Prediction")
#  Header 
st.title("Employee Salary Analytics & Prediction")
st.markdown("---")
#  Tabs for Clean UI 
tab1, tab2 = st.tabs(["Prediction Tool", "Data Insights Dashboard"])
with tab1:
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Input Parameters")
        st.info(f"**Experience:** {years} Years\n\n**Rating:** {jobrate}/5.0")
        
    with col2:
        st.subheader("Results")
        if predict_btn:
            X = np.array([[years, jobrate]])
            prediction = int(model.predict(X)[0])
            
            st.metric("Estimated Annual Salary", f"${prediction:,}")
            
            # Confidence Range logic
            st.write(f"**Estimated Range (±10%):** ${int(prediction*0.9):,} - ${int(prediction*1.1):,}")
            st.success("Prediction based on Linear Regression Model")
        else:
            st.write("Adjust the sidebar and click **Predict** to see results.")
with tab2:
    st.subheader(" Organizational Salary Trends") 
    c1, c2 = st.columns(2)  
    with c1:
        # 1. Department vs Salary (Sorted Bar Chart)
        dept_salary = data.groupby("Department")["Annual Salary"].mean().reset_index().sort_values("Annual Salary", ascending=False)
        fig1 = px.bar(dept_salary, x="Department", y="Annual Salary", 
                     title="Average Salary by Department",
                     color="Annual Salary", color_continuous_scale='Blues')
        st.plotly_chart(fig1, width="stretch")
    with c2:
        # 2. Experience vs Salary (Box Plot)
        fig2 = px.box(data, x="Years", y="Annual Salary", 
                     title="Salary Distribution by Years of Experience",
                     color_discrete_sequence=['#636EFA'])
        st.plotly_chart(fig2, width="stretch")
    # 3. Job Rate vs Salary (Violin Plot)
    st.markdown("---")
    st.subheader("Job Rate vs Salary")
    fig3 = px.violin(data, x="Job Rate", y="Annual Salary", 
                    box=True, points="all", 
                    title="Salary Spread across Job Ratings",
                    color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig3, width="stretch")
st.divider()
st.caption("Developed for Portfolio | Data Source: Employees.xlsx")