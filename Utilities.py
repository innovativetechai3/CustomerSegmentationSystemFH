# *****************************
# Customer Segmentation System
# Utilities.py
# *****************************

# Import required libraries
import streamlit as st
import joblib
import os
from pathlib import Path
import base64

import warnings
warnings.filterwarnings("ignore")

# Project Paths
BASE_DIR = Path(__file__).resolve().parent
LOGO = BASE_DIR /"css_logo.png"
BLOGO = BASE_DIR /"ITLogo.png"

# Load Logos
with open(LOGO, "rb") as img_file:
    logo_base64 = base64.b64encode(img_file.read()).decode()

with open(BLOGO, "rb") as bimg_file:
    blogo_base64 = base64.b64encode(bimg_file.read()).decode()

def load_css():
    css=Path("style.css")
    if css.exists():
        st.markdown(f"<style>{css.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Load trained model, scaler and feature columns
@st.cache_resource
def load_customer_model():


    model_path = os.path.join(
        BASE_DIR,
        "customer_segmentation.pkl"
    )


    scaler_path = os.path.join(
        BASE_DIR,
        "customer_scaler.pkl"
    )


    columns_path = os.path.join(
        BASE_DIR,
        "customer_columns.pkl"
    )


    model = joblib.load(
        model_path
    )


    scaler = joblib.load(
        scaler_path
    )


    columns = joblib.load(
        columns_path
    )


    return model, scaler, columns

# Customer segment names
SEGMENT_NAMES = {

    0: "Budget Customer",

    1: "Regular Customer",

    2: "New / Low Engagement",

    3: "VIP Customer",

    4: "Premium Customer"

}

# Business recommendations for each customer segment
SEGMENT_STRATEGY = {


"Budget Customer":

"""
💰 Focus Strategy:

• Discount campaigns
• Affordable product recommendations
• Promotional offers
• Price-sensitive engagement
""",

"Regular Customer":

"""
🛒 Focus Strategy:

• Cross-selling opportunities
• Personalized recommendations
• Increase purchase frequency
• Loyalty rewards
""",

"New / Low Engagement":

"""
🌱 Focus Strategy:

• Re-engagement campaigns
• Welcome offers
• Product awareness
• Email marketing
""",

"VIP Customer":

"""
👑 Focus Strategy:

• Premium loyalty programs
• Exclusive offers
• Personalized services
• Retention campaigns
""",

"Premium Customer":

"""
💎 Focus Strategy:

• Luxury product recommendations
• VIP treatment
• Early access offers
• Relationship management
"""

}

# Header
def show_header():
    img = f'<img src="data:image/png;base64,{logo_base64}">' if logo_base64 else ""
    st.markdown(f"""
    <div class="header">
      {img}
      <div>
        <h1>Customer Segmentation System</h1>
        <p>Turning Customer Data into Business Value</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

# Home page hero section
def home_hero():
    st.markdown("""
    <div class="hero">
      <h2>Transform Customer Data Into Smarter Business Decisions</h2>
      <p>Understand customer behaviour, discover valuable customer groups 
      and support better marketing decisions through intelligent analytics.</p>
      <div class="hero-btn">🔍 Analyze Customer</div>
    </div>
    """,unsafe_allow_html=True)

# About page hero
def about_hero():
    st.markdown("""
        <div class="about_hero">
          <h2>🎯 Why This Project Matters</h2>
          <p>Organizations that understand their customers make better strategic
            decisions. Customer segmentation enables businesses to move beyond
            generic marketing by identifying unique customer groups and delivering
            personalized experiences.By integrating Machine Learning with Business Intelligence,
            this system helps organizations improve customer satisfaction,
            increase marketing effectiveness, optimize resource allocation,
            and maximize long-term profitability.</p>
          <div class="hero-btn">🔍 Analyze Customer</div>
        </div>
        """, unsafe_allow_html=True)

# InsightnVisualization page hero section
def visual_hero():
    st.markdown("""
       <div class="profile-header">
       <h2>📈 Business Intelligence Dashboard</h2>

       <p>
       Transform customer segmentation results into actionable business insights.
       This dashboard helps business managers understand customer behaviour,
       identify valuable customer groups, evaluate purchasing trends,
       and support data-driven marketing decisions.
       </p><div class="hero-btn">🔍 Analyze Customer</div>

       </div>
       """, unsafe_allow_html=True)

def show_disclaimer():

    st.info(
        """
        This system provides customer segmentation
        insights using machine learning.
        Results should support business decisions
        and not replace human judgment.
        """
    )

# Page Configuration
def configure_page():
    st.set_page_config(
        page_title="Customer Segmentation System",
        page_icon="css_logo.png",
        layout="wide",
        initial_sidebar_state="expanded"
    )

# Customer prediction
def predict_customer_segment(customer_data):

    model, scaler, columns = load_customer_model()


    # Convert dataframe into correct order

    customer_data = customer_data.reindex(
        columns=columns,
        fill_value=0
    )

    # Scaling

    scaled_data = scaler.transform(
        customer_data
    )

    # Prediction

    cluster = model.predict(
        scaled_data
    )

    return cluster[0]

def get_segment_name(cluster):

    return SEGMENT_NAMES.get(
        cluster,
        "Unknown"
    )

def capability_cards():

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.info("👥")
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Customer
            </h3>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Profiling
            </h3>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.info("🧠")
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Smart
            </h3>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Segmentation
            </h3>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.info("📊")
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Business
            </h3>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Insights
            </h3>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.info("🎯")
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Marketing
            </h3>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <h3 style="padding-left:20px;">
                Strategy
            </h3>
            """,
            unsafe_allow_html=True
        )

def why_choose():

    st.markdown(
        '<div class="section-title">Why Businesses Choose This System</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            '<div class="benefit-card">Identify High-Value Customers</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="benefit-card">Improve Customer Retention</div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="benefit-card">Support Data-Driven Decision Making</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="benefit-card">Optimize Marketing Campaigns</div>',
            unsafe_allow_html=True
        )

def workflow():

    st.markdown(
        '<div class="section-title">How It Works</div>',
        unsafe_allow_html=True
    )

    steps = [
        "Customer Data",
        "Behavior Analysis",
        "Smart Segmentation",
        "Business Insights",
        "Marketing Strategy"
    ]

    for i, step in enumerate(steps):

        st.markdown(
            f"""
            <div class="workflow-box">
                {step}
            </div>
            """,
            unsafe_allow_html=True
        )

        if i < len(steps)-1:
            st.markdown(
                '<div class="arrow">▼</div>',
                unsafe_allow_html=True
            )

# Footer
def footer():

    st.divider()

    st.markdown(f"""
    <div style="
        background:linear-gradient(135deg,#F8FAFC,#EEF4FF);
        padding:25px;
        border-radius:10px;
        text-align:center;
        border:1px solid #D6E4FF;
    ">

    <img src="data:image/png;base64,{logo_base64}" width="150">

    <h2 style="margin:10px 0 5px 0;color:#0F4C81;">
    Customer Segmentation System
    </h2>

    <p style="font-size:18px;margin:5px;color:#334155;">
     <b>Our Vision: See. Segment.Succeed Business. 🚀️</b>
    </p>

    <p style="font-size:18px;margin:5px;">
    <b>Version:</b> 1.0
    </p>

    <p style="font-size:18px;margin:5px;">
    <b>Developed By:</b> FH
    </p>

    <p style="font-size:18px;margin:5px;">
    <b>Project Type:</b> Unsupervised Machine Learning (Customer Segmentation using K-Means Clustering)</p>

    <hr>

    <p style="font-size:18px;color:#ffffff;background:linear-gradient(135deg,#1E3A8A,#2563EB);padding:10px;border-radius:8px;box-shadow:0 8px 22px rgba(0,0,0,.08);border:1px solid #E5E7EB;">
    <b>© 2026 Customer Segmentation System:</b> Developed for Educational Purposes
    </p>

    <table style="width:100%;margin-top:10px;">
        <tr>
            <td style="font-size:18px;color:#ffffff;background:linear-gradient(135deg,#1E3A8A,#2563EB);padding:10px;border-radius:8px;box-shadow:0 8px 22px rgba(0,0,0,.08);border:1px solid #E5E7EB;">
                <b>Machine Learning Project:</b> By Innovative Tech
                <img src="data:image/png;base64,{blogo_base64}"
                     width="42"
                     style="vertical-align:middle;border-radius:50%;margin-left:8px;">
            </td>
        </tr>
    </table>

    </div>
    """, unsafe_allow_html=True)

# System Status
def system_status():
    st.sidebar.markdown(
        """
    <div style="
    background:#475569;
    padding:20px;
    border-radius:16px;
    border:1px solid #E5E7EB;
    box-shadow:0 4px 12px rgba(0,0,0,0.08);
    color:#1E3A8A;
    ">

    <h4 style="
    margin:0;
    font-size:20px;
    font-weight:700;
    ">
    ⚙ System Status
    </h4>

    <div style="
    margin-top:15px;
    font-size:22px;
    font-weight:700;
    color:#16A34A;
    ">
    🟢 Ready
    </div>

    <hr style="margin:15px 0;">

    <div style="font-size:18px;color:#475569;">
    Version
    </div>

    <div style="
    font-size:22px;
    font-weight:700;
    margin-bottom:12px;
    ">
    1.0
    </div>

    <div style="font-size:18px;color:#475569;">
    Customer Segments
    </div>

    <div style="
    font-size:22px;
    font-weight:700;
    ">
    5
    </div>

    </div>
    """,
        unsafe_allow_html=True
    )


