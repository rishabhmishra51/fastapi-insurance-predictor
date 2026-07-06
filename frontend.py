import streamlit as st
import requests
import json

API_URL = "http://localhost:8000/predict" 

# Page configuration
st.set_page_config(page_title="Insurance Premium Predictor", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 10px 0;
    }
    .result-card {
        padding: 25px;
        border-radius: 10px;
        margin: 15px 0;
        border-left: 5px solid;
    }
    .result-low {
        background-color: #d4edda;
        border-left-color: #28a745;
    }
    .result-medium {
        background-color: #fff3cd;
        border-left-color: #ffc107;
    }
    .result-high {
        background-color: #f8d7da;
        border-left-color: #dc3545;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("🏥 Insurance Premium Category Predictor")
st.markdown("---")

# Introduction section
with st.expander("ℹ️ How This Works", expanded=False):
    st.markdown("""
    This tool predicts your insurance premium category based on your health and lifestyle factors:
    - **Personal Information**: Age, occupation, income
    - **Health Metrics**: Height, weight (BMI calculation)
    - **Lifestyle**: Smoking habits, location
    
    The prediction helps determine whether your premium falls in the **Low**, **Medium**, or **High** category.
    """)

st.markdown("### Enter Your Details")

# Create two columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Personal Information")
    age = st.number_input(
        "Age (years)", 
        min_value=1, max_value=119, value=30,
        help="Your current age in years"
    )
    
    occupation = st.selectbox(
        "Occupation",
        ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job'],
        help="Your primary occupation"
    )
    
    income_lpa = st.number_input(
        "Annual Income (LPA)", 
        min_value=0.1, value=10.0, step=0.5,
        help="Annual income in Lakhs Per Annum (LPA)"
    )
    
    city = st.text_input(
        "City", 
        value="Mumbai",
        help="Your current city of residence"
    )

with col2:
    st.subheader("🏋️ Health Metrics")
    weight = st.number_input(
        "Weight (kg)", 
        min_value=1.0, value=65.0, step=0.1,
        help="Your body weight in kilograms"
    )
    
    height = st.number_input(
        "Height (m)", 
        min_value=0.5, max_value=2.5, value=1.7, step=0.01,
        help="Your height in meters"
    )
    
    smoker = st.selectbox(
        "Smoking Status", 
        options=[False, True],
        format_func=lambda x: "Non-smoker" if x == False else "Smoker",
        help="Do you smoke regularly?"
    )

st.markdown("---")

# Calculate and display health metrics
st.subheader("📊 Your Health Analysis")

col_bmi, col_risk = st.columns(2)

with col_bmi:
    bmi = weight / (height ** 2)
    
    if bmi < 18.5:
        bmi_status = "🟢 Underweight"
        bmi_color = "#28a745"
    elif bmi < 25:
        bmi_status = "🟢 Normal Weight"
        bmi_color = "#28a745"
    elif bmi < 30:
        bmi_status = "🟡 Overweight"
        bmi_color = "#ffc107"
    else:
        bmi_status = "🔴 Obese"
        bmi_color = "#dc3545"
    
    st.metric("BMI (Body Mass Index)", f"{bmi:.2f}", bmi_status)
    st.write(f"**BMI Status**: {bmi_status}")

with col_risk:
    # Determine lifestyle risk
    if smoker and bmi > 30:
        lifestyle_risk = "🔴 High Risk"
        risk_description = "Smoking + Obesity"
    elif smoker or bmi > 27:
        lifestyle_risk = "🟡 Medium Risk"
        risk_description = "Smoking or High BMI"
    else:
        lifestyle_risk = "🟢 Low Risk"
        risk_description = "No major risk factors"
    
    st.metric("Lifestyle Risk", lifestyle_risk)
    st.write(f"**Reason**: {risk_description}")

st.markdown("---")

# Prediction button
col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])

with col_btn2:
    predict_button = st.button("🔮 Predict Premium Category", key="predict_btn", use_container_width=True)

if predict_button:
    with st.spinner("⏳ Analyzing your profile..."):
        input_data = {
            "age": age,
            "weight": weight,
            "height": height,
            "income_lpa": income_lpa,
            "smoker": smoker,
            "city": city,
            "occupation": occupation
        }

        try:
            response = requests.post(API_URL, json=input_data)
            
            if response.status_code == 200:
                result = response.json()
                predicted_category = result['predicted_category']
                
                st.markdown("---")
                st.markdown("### 🎯 Prediction Result")
                
                # Color code the result
                if predicted_category.lower() == "low":
                    result_class = "result-low"
                    emoji = "✅"
                    explanation = "Excellent! You fall in the **Low premium** category. Your health profile suggests lower insurance risk."
                elif predicted_category.lower() == "medium":
                    result_class = "result-medium"
                    emoji = "⚠️"
                    explanation = "You fall in the **Medium premium** category. Some health factors may increase your premium."
                else:
                    result_class = "result-high"
                    emoji = "⛔"
                    explanation = "You fall in the **High premium** category. Multiple health/lifestyle risk factors are present."
                
                st.markdown(f"""
                <div class="result-card {result_class}">
                    <h2 style="margin: 0;">{emoji} Premium Category: <strong>{predicted_category.upper()}</strong></h2>
                    <p style="margin: 10px 0 0 0;">{explanation}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Detailed breakdown
                st.markdown("### 📋 Detailed Profile Analysis")
                
                col_detail1, col_detail2 = st.columns(2)
                
                with col_detail1:
                    st.write("**Your Information Summary:**")
                    st.json({
                        "Age": age,
                        "BMI": f"{bmi:.2f}",
                        "Annual Income (LPA)": income_lpa,
                        "City": city,
                        "Occupation": occupation,
                        "Smoking Status": "Yes" if smoker else "No"
                    })
                
                with col_detail2:
                    st.write("**Risk Factors Assessment:**")
                    st.json({
                        "BMI Status": bmi_status,
                        "Lifestyle Risk": lifestyle_risk,
                        "Smoking": "Yes" if smoker else "No",
                        "Age Group": "Young (18-24)" if age < 25 else "Adult (25-44)" if age < 45 else "Middle-aged (45-59)" if age < 60 else "Senior (60+)",
                        "Income Level": "Low" if income_lpa < 5 else "Medium" if income_lpa < 10 else "High"
                    })
                
                st.markdown("---")
                st.success("✅ Prediction completed successfully!")
                
            else:
                st.error(f"❌ API Error: {response.status_code}")
                st.write(response.text)
                
        except requests.exceptions.ConnectionError:
            st.error("❌ Connection Error")
            st.write("Could not connect to the FastAPI server. Make sure it's running on http://localhost:8000")
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; margin-top: 30px;'>
    <p><strong>Insurance Premium Predictor v1.0</strong></p>
    <p>For educational and informational purposes only.</p>
</div>
""", unsafe_allow_html=True)
