import streamlit as st

st.title("💪 BMI CALCULATOR 💪")
st.write("Please enter your required details for calculation ")
name=st.text_input("Enter Your Name")
col1,col2=st.columns(2)
height=col1.number_input("Enter your Height ")
units=col2.selectbox("Select measurement",["cm","feet","inches"])
weight=col1.number_input("Enter your weight")
unit1=col2.selectbox("select measurement",["kg","lbs"])

if st.button("Calculate my BMI"):
    if units=="cm"and unit1=="kg":
        bmi=weight/(height/100)**2
    elif units=="feet"and unit1=="kg":
        bmi=weight/(height*0.3048)**2
    elif units=="inches"and unit1=="kg":
        bmi=weight/(height*0.0254)**2
    elif units=="cm"and unit1=="lbs":
        bmi=weight*0.453592/(height/100)**2
    elif units=="feet"and unit1=="lbs":
        bmi=(weight/(height*12)**2)*703
    elif units=="inches"and unit1=="lbs":
        bmi=(weight/(height)**2)*703
    st.write(f"{name},Your BMI is {bmi:.2f}")