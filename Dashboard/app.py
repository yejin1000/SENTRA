import streamlit as st
import os
import pandas as pd
from supabase import create_client
from datetime import datetime

st.set_page_config(page_title="AI SOT Dashboard", layout="wide")
st.title("🧭 AI SOT Dashboard (Supabase)")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    st.error("Supabase URL or Key not configured. Please set in environment.")
else:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    data = supabase.table("tickets").select("*").order("created_at", desc=True).limit(500).execute().data or []

    if not data:
        st.info("No tickets available.")
    else:
        df = pd.DataFrame(data)
        df["created_at"] = pd.to_datetime(df["created_at"])

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Tickets", len(df))
        with col2:
            st.metric("Open Tickets", len(df[df["status"] != "closed"]) if "status" in df.columns else len(df))
        with col3:
            priority_map = {"High": 3, "Medium": 2, "Low": 1}
            avg_priority = df["priority"].map(priority_map).mean() if "priority" in df.columns else "N/A"
            st.metric("Avg Priority (approx)", avg_priority)

        st.subheader("Filters")
        categories = df["category"].unique().tolist() if "category" in df.columns else []
        selected_categories = st.multiselect("Category", categories, default=categories)

        filtered_df = df[df["category"].isin(selected_categories)]

        st.subheader("Tickets Table")
        st.dataframe(filtered_df)
