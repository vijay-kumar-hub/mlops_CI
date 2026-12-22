import streamlit as st 

st.title("Power Calculator")

st.write("Enter a number")

n=st.number_input("Enter integer",value=1,step=1)
sq=n**2
cube=n**3
fifth=n**5

st.write(f"square of {n}={sq}")
st.write(f"cube of {n}={cube}")
st.write(f"fifth_power of {n}={fifth}")