import streamlit as st
import pandas as pd
from faker import Faker
import plotly.express as px

st.title('SynthData Lab - Synthetic Data Generator')
st.subheader('Programmable tool for devs: Generate realistic test data')

num_rows = st.slider('Rows', 100, 10000, 1000)
fields = st.multiselect('Fields', ['name', 'email', 'address', 'phone', 'company', 'date'])

if st.button('Generate Data'):
    fake = Faker()
    data = {f: [getattr(fake, f)() for _ in range(num_rows)] for f in fields}
    df = pd.DataFrame(data)
    st.dataframe(df)
    csv = df.to_csv().encode()
    st.download_button('Download CSV', csv, 'synthetic_data.csv')