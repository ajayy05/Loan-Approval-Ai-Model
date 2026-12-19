import streamlit as st 
import joblib
model = joblib.load("loanai.pkl")
st.set_page_config(
    page_title="LoanWise",
    page_icon="🏦",layout="wide"
)
st.sidebar.header("LoanWise")
st.sidebar.image("https://tse3.mm.bing.net/th/id/OIP.g-mHIwgSbKCariWMQazXLQAAAA?r=0&rs=1&pid=ImgDetMain&o=7&rm=3")
st.sidebar.button("🏠 Home", use_container_width=True)
# Title
st.title("🏦 Loan Approval Prediction")
st.write("AI Based Loan Eligibility Prediction System")
st.divider()
st.subheader("✨ Features")
st.write("🏦 Loan Eligibility Prediction")
st.write("📊 Income & Credit Score Analysis")
st.write("🤖 AI-Based Loan Assessment")
st.write("⚡ Instant Prediction Results")
st.subheader("Enter Customer Details")
st.divider()
col1,col2,col3 = st.columns(3)
with col1 :
   a=  st.number_input("Enter Your Monthly Income",min_value=0,value=30000)
with col2:
    b= st.number_input("Eter Your Credit_Score",min_value=300,max_value=900,value=600)    
with col3:
   c= st.number_input("Enter Your Loan Amount",min_value=0,value=100000)    
if st.button("Predict Loan Approval",use_container_width=True):
    prediction = model.predict([[a,b,c]])    
    st.write(prediction)
    st.divider()
    if prediction[0]==1:
     st.success("Congratulation loan approved")
    else:
     st.error("Sorry Loan not approved")    
st.divider()
st.caption("Powered by Python,Machine Learning, Scikit-learn & Streamlit")    
