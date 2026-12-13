
import streamlit as st

st.title("📊 Marks Table")

# Three columns
col1, col2, col3 = st.columns(3)

# TODO 1: Number inputs
maths = col1.number_input("Maths", min_value=0, max_value=100, value=80)

physics = col2.number_input("Physics", min_value=0, max_value=100, value=85)

chemistry = col3.number_input("Chemistry", min_value=0, max_value=100, value=90)

# TODO 2: Calculate average
average = (maths + physics + chemistry) / 3

# TODO 3: Display average
st.metric("Average", f"{average:.1f}")

# TODO 4: Bar chart
data = {
    "Subject": ["Maths", "Physics", "Chemistry"],
    "Marks": [maths, physics, chemistry]
}

st.bar_chart(data, x="Subject", y="Marks")

# TODO 5: Distinction
if average >= 75:
    st.success("🏆 Distinction!")
