# *****************************
# Customer Segmentation System
# About.py
# *****************************

# Import required libraries
import streamlit as st

import warnings
warnings.filterwarnings("ignore")

# Reusable UI Functions
from Utilities import (
    about_hero,
    system_status,
    footer,
)

def show():

    # Display page hero section
    about_hero()

    # Display system status
    system_status()



    st.markdown("<br>", unsafe_allow_html=True)

    # Project introduction
    st.markdown("""
    <div class="section-title">

    🌟 Project Overview

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""

    <div class="analysis-info">

    <h3>Customer Segmentation System</h3>

    <p>

    Customer Segmentation System is a modern Business Intelligence
    and Machine Learning application developed to help organizations
    better understand their customers through data-driven analytics.

    Instead of treating every customer equally, the system discovers
    meaningful customer groups based on purchasing behaviour,
    demographics, spending habits, and shopping patterns.

    These insights enable businesses to improve customer engagement,
    personalize marketing campaigns, optimize resource allocation,
    and increase long-term profitability.</p>

    </div>

    """, unsafe_allow_html=True)

    st.divider()

    # Project mission
    st.markdown("""

    <div class="section-title">

    🎯 Project Mission

    </div>

    """, unsafe_allow_html=True)

    st.info("""

Our mission is to transform raw customer information into
meaningful business knowledge by applying Machine Learning
techniques that support intelligent decision-making.

The system empowers organizations to identify customer
segments, understand buying behaviour, improve customer
relationships, and create highly targeted marketing strategies.

""")

    st.divider()

    # CORE OBJECTIVES
    st.markdown("""

    <div class="section-title">

    🚀 Project Objectives

    </div>

    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.success("""

### 📊 Customer Intelligence

Analyze customer demographics,
income, purchasing behaviour,
and shopping patterns.

""")

        st.success("""

### 🤖 Machine Learning

Discover hidden customer
segments using the
K-Means Clustering algorithm.

""")

    with col2:

        st.success("""

### 💼 Business Analytics

Generate meaningful dashboards,
interactive charts,
and executive reports.

""")

        st.success("""

### 📈 Decision Support

Provide actionable business
recommendations for
marketing and customer retention.

""")

    st.divider()

    # SYSTEM OVERVIEW
    st.markdown("""

<div class="section-title">

🏢 System Overview

</div>

""", unsafe_allow_html=True)

    st.markdown("""
    <div class="about-text">

    The Customer Segmentation System combines
    Business Intelligence, Data Analytics,
    and Machine Learning into a single
    interactive application.

    The system enables users to:

    <ul>
    <li>Create customer profiles</li>
    <li>Analyze customer characteristics</li>
    <li>Predict customer segments</li>
    <li>Visualize business insights</li>
    <li>Evaluate purchasing behaviour</li>
    <li>Support executive decision-making</li>
    <li>Generate downloadable business reports</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

    # BUSINESS CHALLENGE
    st.markdown("""
    <div class="challenge-card">

    <h3>📌 Business Challenge</h3>

    <p>

    Modern organizations generate massive volumes of customer data every day.
    However, converting that information into actionable business knowledge
    remains one of the biggest challenges.

    Traditional marketing approaches often treat every customer similarly,
    leading to inefficient campaigns, lower customer satisfaction,
    and reduced marketing return on investment (ROI).

    Customer Segmentation solves this challenge by automatically identifying
    groups of customers with similar characteristics, allowing businesses
    to make smarter, data-driven decisions.

    </p>

    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Business value
    st.markdown("""
    <div class="section-title">
    
    💼 Business Value
    
    </div> """, unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:

        st.success("""
        📈 Marketing
    
        ✔ Better Customer Targeting
    
        ✔ Personalized Campaigns
    
        ✔ Improved Customer Retention
    
        ✔ Higher Campaign Performance
    
        ✔ Customer Lifetime Value
    
        """)
        with c2:
            st.success("""
        🏢 Business
    
        ✔ Data-Driven Decisions
    
        ✔ Revenue Optimization
    
        ✔ Resource Allocation
    
        ✔ Customer Satisfaction
    
        ✔ Sustainable Business Growth
    
        """)

        st.divider()

    # Business intelligence features
    st.markdown("""

    <div class="section-title">

    📈 Business Intelligence Capabilities

    </div>

    """, unsafe_allow_html=True)

    capabilities = [

        "📊 Executive KPI Dashboard",

        "👥 Customer Segment Distribution",

        "💰 Revenue Analysis",

        "💳 Customer Spending Analysis",

        "🏦 Income Analysis",

        "🛒 Purchase Behaviour Analysis",

        "🌟 High-Value Customer Identification",

        "📋 Business Performance Summary",

        "💡 Marketing Recommendations",

        "📥 Downloadable Business Reports"

    ]

    col1, col2 = st.columns(2)

    half = len(capabilities) // 2

    with col1:

        for item in capabilities[:half]:
            st.markdown(f"""

    <div class="benefit-card">

    {item}

    </div>

    """, unsafe_allow_html=True)

    with col2:

        for item in capabilities[half:]:
            st.markdown(f"""

    <div class="benefit-card">

    {item}

    </div>

    """, unsafe_allow_html=True)

    st.divider()

    # Disclaimer
    st.markdown("""

    <div class="warning-card">

    <div class="warning-icon">

    ⚠️

    </div>

    <div class="warning-text">

    This system provides customer segmentation insights using machine learning. Results should support business decisions and not replace human judgment.

    </div>

    </div>

    """, unsafe_allow_html=True)

    # Display footer
    footer()