# *****************************
# Customer Segmentation System
# Customer_Profile.py
# *****************************

# Import required libraries
import streamlit as st
import pandas as pd
from datetime import datetime
from datetime import date

import warnings
warnings.filterwarnings("ignore")

# Reusable UI Functions
from Utilities import (
    system_status,
    footer
)

def show():

    # Display system status
    system_status()

    # Session state
    if "customer_data" not in st.session_state:
        st.session_state.customer_data = None

    # Customer information
    st.markdown("## 👤 Customer Information")

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input(
            "Income",
            min_value=0.0,
            value=50000.0,
            step=1000.0
        )

        year_birth = st.number_input(
            "Year of Birth",
            min_value=1940,
            max_value=datetime.now().year,
            value=1985
        )

        education = st.selectbox(
            "Education",
            [
                "Basic",
                "Graduation",
                "Master",
                "PhD"
            ]
        )

    with col2:

        marital_status = st.selectbox(
            "Marital Status",
            [
                "Married",
                "Single",
                "Together",
                "Widow",
                "Other"
            ]
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            year = st.selectbox("Year", range(1920, 2027), index=6)

        with col2:
            month = st.selectbox("Month", range(1, 13))

        with col3:
            day = st.selectbox("Day", range(1, 32))

        customer_since = date(year, month, day)

        recency = st.number_input(
            "Recency (Days Since Last Purchase)",
            min_value=0,
            max_value=100,
            value=30,
            step=1
        )

    # Family information
    st.markdown("---")
    st.markdown("## 👨‍👩‍👧 Family Information")

    col1, col2 = st.columns(2)

    with col1:

        kidhome = st.number_input(
            "Children at Home",
            min_value=0,
            max_value=5,
            value=0
        )

    with col2:

        teenhome = st.number_input(
            "Teenagers at Home",
            min_value=0,
            max_value=5,
            value=0
        )

    st.markdown("---")
    st.markdown("## 💰 Spending Information")

    # Spending information
    col1, col2 = st.columns(2)

    with col1:

        mnt_wines = st.number_input(
            "Wine Products",
            min_value=0.0,
            value=100.0,
            step=10.0
        )

        mnt_fruits = st.number_input(
            "Fruit Products",
            min_value=0.0,
            value=20.0,
            step=5.0
        )

        mnt_meat = st.number_input(
            "Meat Products",
            min_value=0.0,
            value=150.0,
            step=10.0
        )

    with col2:

        mnt_fish = st.number_input(
            "Fish Products",
            min_value=0.0,
            value=30.0,
            step=5.0
        )

        mnt_sweets = st.number_input(
            "Sweet Products",
            min_value=0.0,
            value=20.0,
            step=5.0
        )

        mnt_gold = st.number_input(
            "Gold Products",
            min_value=0.0,
            value=40.0,
            step=5.0
        )

    # Purchase information
    st.markdown("---")
    st.markdown("## 🛒 Purchase Information")

    col1, col2 = st.columns(2)

    with col1:

        deals = st.number_input(
            "Deals Purchases",
            min_value=0,
            value=2
        )

        web = st.number_input(
            "Web Purchases",
            min_value=0,
            value=5
        )

        catalog = st.number_input(
            "Catalog Purchases",
            min_value=0,
            value=3
        )

    with col2:

        store = st.number_input(
            "Store Purchases",
            min_value=0,
            value=5
        )

        web_visits = st.number_input(
            "Web Visits Per Month",
            min_value=0,
            value=6
        )

    # Marketing campaign information
    st.markdown("---")
    st.markdown("## 📢 Marketing Campaigns")

    col1, col2 = st.columns(2)

    with col1:

        accepted_cmp1 = st.selectbox(
            "Accepted Campaign 1",
            [0, 1]
        )

        accepted_cmp2 = st.selectbox(
            "Accepted Campaign 2",
            [0, 1]
        )

        accepted_cmp3 = st.selectbox(
            "Accepted Campaign 3",
            [0, 1]
        )

    with col2:

        accepted_cmp4 = st.selectbox(
            "Accepted Campaign 4",
            [0, 1]
        )

        accepted_cmp5 = st.selectbox(
            "Accepted Campaign 5",
            [0, 1]
        )

    # Customer response
    st.markdown("---")
    st.markdown("## 📋 Customer Feedback")

    col1, col2 = st.columns(2)

    with col1:

        complain = st.selectbox(
            "Complaint Registered",
            [0, 1]
        )

    with col2:

        response = st.selectbox(
            "Accepted Latest Campaign",
            [0, 1]
        )

    st.markdown("---")

    # Feature engineering
    age = datetime.now().year - year_birth

    customer_tenure = datetime.now().year - customer_since.year

    children = kidhome + teenhome

    if marital_status in ["Married", "Together"]:
        family_size = children + 2
    else:
        family_size = children + 1

    total_spending = (
        mnt_wines
        + mnt_fruits
        + mnt_meat
        + mnt_fish
        + mnt_sweets
        + mnt_gold
    )

    total_purchases = (
        web
        + catalog
        + store
    )

    # Save customer profile
    if st.button("💾 Save Customer Profile"):

        customer = pd.DataFrame({

            "Income":[income],
            "Recency":[recency],

            "MntWines":[mnt_wines],
            "MntFruits":[mnt_fruits],
            "MntMeatProducts":[mnt_meat],
            "MntFishProducts":[mnt_fish],
            "MntSweetProducts":[mnt_sweets],
            "MntGoldProds":[mnt_gold],

            "NumDealsPurchases":[deals],
            "NumWebPurchases":[web],
            "NumCatalogPurchases":[catalog],
            "NumStorePurchases":[store],
            "NumWebVisitsMonth":[web_visits],

            "AcceptedCmp3":[accepted_cmp3],
            "AcceptedCmp4":[accepted_cmp4],
            "AcceptedCmp5":[accepted_cmp5],
            "AcceptedCmp1":[accepted_cmp1],
            "AcceptedCmp2":[accepted_cmp2],

            "Complain":[complain],
            "Response":[response],

            "Age":[age],
            "Customer_Tenure":[customer_tenure],
            "Children":[children],
            "Family_Size":[family_size],
            "Total_Spending":[total_spending],
            "Total_Purchases":[total_purchases],

            "Education_Basic":[1 if education=="Basic" else 0],
            "Education_Graduation":[1 if education=="Graduation" else 0],
            "Education_Master":[1 if education=="Master" else 0],
            "Education_PhD":[1 if education=="PhD" else 0],

            "Marital_Status_Married":[1 if marital_status=="Married" else 0],
            "Marital_Status_Other":[1 if marital_status=="Other" else 0],
            "Marital_Status_Single":[1 if marital_status=="Single" else 0],
            "Marital_Status_Together":[1 if marital_status=="Together" else 0],
            "Marital_Status_Widow":[1 if marital_status=="Widow" else 0]

        })

        st.session_state.customer_data = customer

        # Store customer information for display in other pages
        st.session_state.customer_info = {

            "Income": income,
            "Age": age,
            "Education": education,
            "Marital_Status": marital_status,

            "Children": children,
            "Family_Size": family_size,
            "Customer_Tenure": customer_tenure,

            "Recency": recency,

            "Total_Spending": total_spending,
            "Total_Purchases": total_purchases,

            "MntWines": mnt_wines,
            "MntFruits": mnt_fruits,
            "MntMeatProducts": mnt_meat,
            "MntFishProducts": mnt_fish,
            "MntSweetProducts": mnt_sweets,
            "MntGoldProds": mnt_gold,

            "NumWebPurchases": web,
            "NumCatalogPurchases": catalog,
            "NumStorePurchases": store,
            "NumDealsPurchases": deals,
            "NumWebVisitsMonth": web_visits,

            "AcceptedCmp1": accepted_cmp1,
            "AcceptedCmp2": accepted_cmp2,
            "AcceptedCmp3": accepted_cmp3,
            "AcceptedCmp4": accepted_cmp4,
            "AcceptedCmp5": accepted_cmp5,

            "Response": response,
            "Complain": complain

        }

        st.success("✅ Customer profile saved successfully!")

    #Display footer
    footer()