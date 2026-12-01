import streamlit as st

conn = st.connection("mariadb", type="sql")

df = conn.query('SELECT * from Mode;', ttl=600)

st.write("Test string")

st.dataframe(df)