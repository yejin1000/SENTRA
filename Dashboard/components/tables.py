import streamlit as st

def render_ticket_table(df):
    st.dataframe(df)
