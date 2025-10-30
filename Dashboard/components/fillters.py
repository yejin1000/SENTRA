import streamlit as st

def category_filter(df):
    categories = df['category'].unique().tolist() if 'category' in df.columns else []
    selected = st.multiselect('Filter by Category', categories, default=categories)
    filtered_df = df[df['category'].isin(selected)]
    return filtered_df
