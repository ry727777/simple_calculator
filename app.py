import streamlit as st

st.set_page_config(page_title = "Calculator")
st.title("Simple Calculator")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

operation = st.selectbox(
    "Select operation",
    ("Addition", "Subtraction", "Multiplication", "Division")
)


# calculate
if st.button("Calculate"):
    try:
        if operation == "Addition":
            result  = num1 + num2
        elif operation == "Subtraction":
            result = num1 - num2
        elif operation == "Multiplication":
            result = num1 * num2
        elif operation == "Division":
            if num2 == 0:
                st.error("Can not divide by 0.")
                st.stop()
            result = num1/num2

        st.success(f"Result: {result}")
    except Exception as e:
        st.error(f"Error: {e}")