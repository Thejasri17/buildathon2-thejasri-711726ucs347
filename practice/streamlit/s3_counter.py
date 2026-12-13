
import streamlit as st

st.title("🔢 Counter App")

# Initialize count
if "count" not in st.session_state:
    st.session_state.count = 0

# Display count
st.metric("Current Count", st.session_state.count)

# +1 button
if st.button("+1"):
    st.session_state.count += 1

# -1 button
if st.button("-1"):
    st.session_state.count -= 1

# Reset button
if st.button("Reset"):
    st.session_state.count = 0
