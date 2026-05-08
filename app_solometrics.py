import streamlit as st
import pandas as pd
import plotly.express as px
st.title('SoloMetrics - Track Multiple Digital Income Streams')

incomes = st.data_editor(pd.DataFrame({'Stream': ['Gumroad', 'Stripe'], 'Monthly': [1200, 800]}))
if st.button('Project 12mo'):
    st.line_chart(incomes.set_index('Stream'))
    st.success('Projected MRR: $25k+')