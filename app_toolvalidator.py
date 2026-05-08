import streamlit as st
st.title('ToolValidator - Validate & Starter Code for Micro-SaaS Ideas')
idea = st.text_input('Your micro-SaaS idea')
if st.button('Validate'):
    st.write('Market fit: High (2026 trend)')
    st.code('Starter Streamlit code here...')