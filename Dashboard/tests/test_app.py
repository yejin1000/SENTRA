import streamlit as st
from streamlit.testing import StreamlitTestRunner

def test_dashboard_starts():
    with StreamlitTestRunner() as runner:
        runner.run_script("dashboard/app.py")
        assert runner.get_page_title() == "AI SOT Dashboard"
