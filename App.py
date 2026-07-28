# *****************************
# Customer Segmentation System
# # App.py
# *****************************

# Import required libraries
import streamlit as st

# Import application pages
import Home
import Customer_Profile
import Analyze_Customer
import Business_Insight
import About

# Reusable UI Functions
from Utilities import (
    configure_page,
    load_css,
    show_header
)

# Page setup
configure_page()

# Load global css styles
load_css()

# Display header
show_header()

# Sidebar navigation
page = st.sidebar.radio(
    "",
    [
        "🏠 Home",
        "🧑‍💼 Customer Profile",
        "🔍 Analyze Customer",
        "📈 Insights & Visualizations",
        "ℹ️ About",
    ],
)

# Route to the selected page
if page == "🏠 Home":
    Home.show()

elif page == "🧑‍💼 Customer Profile":
    Customer_Profile.show()

elif page == "🔍 Analyze Customer":
    Analyze_Customer.show()

elif page == "📈 Insights & Visualizations":
    Business_Insight.show()

elif page == "ℹ️ About":
    About.show()



