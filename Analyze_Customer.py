# *****************************
# Customer Segmentation System
# Analyze_Customer.py
# *****************************

# Import required libraries
import streamlit as st
import warnings
warnings.filterwarnings("ignore")

# Reusable UI Functions
from Utilities import (
    system_status,
    predict_customer_segment,
    get_segment_name,
    footer
)

def show():

    # Display system status
    system_status()

    st.markdown(
        """
        <div class="page-title">
            <h1>Customer Segmentation Analysis</h1>
            <p>
            Review the customer's profile, predict the customer segment,
            and explore business insights and recommendations.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Check customer data
    if "customer_data" not in st.session_state:

        st.warning("⚠ Please complete the Customer Profile page first.")
        st.stop()

    # Retrieve customer data
    # DataFrame used for ML prediction
    customer_df = st.session_state["customer_data"]

    # Dictionary used for displaying customer information
    if "customer_info" not in st.session_state:
        st.warning("⚠️ Please predict a customer first.")
        st.stop()

    customer = st.session_state["customer_info"]

    # Customer summary
    st.markdown("## Customer Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Age", customer["Age"])
        st.metric("Income", f"${customer['Income']:,.0f}")

    with col2:
        st.metric("Education", customer["Education"])
        st.metric("Marital Status", customer["Marital_Status"])

    with col3:
        st.metric("Children", customer["Children"])
        st.metric("Customer Tenure", f"{customer['Customer_Tenure']} Days")

    # Customer segment prediction
    st.markdown("---")
    st.markdown("## Predicted Customer Segment")

    try:

        # Predict cluster using Utilities
        cluster = predict_customer_segment(customer_df)

        # Get readable segment name
        segment = get_segment_name(cluster)

    except Exception as e:

        st.error(f"Prediction Error: {e}")
        st.stop()

    # Display result

    st.markdown(
        f"""
            <div class="prediction-card">

            <h2>{segment}</h2>

             <p>
            The customer has been assigned to this segment based on
            purchasing behaviour, income, demographics,
            spending habits and engagement level.
            </p>

            </div>
            """,
            unsafe_allow_html=True
   )

    # SEGMENT DESCRIPTION
    segment_info = {

        "VIP Customer": {
            "color": "🟢",
            "description":
                "Premium customers with high income and high purchasing activity.",
            "recommendation":
                "Offer loyalty rewards, exclusive products and VIP services."
        },

        "Premium Customer": {
            "color": "🟣",
            "description":
                "Customers with high income and above-average spending who show strong purchasing potential and brand loyalty.",
            "recommendation":
                "Provide premium product recommendations, personalized offers, early access to new products and exclusive membership benefits."
        },

        "Regular Customers": {
            "color": "🔵",
            "description":
                "Consistent buyers who purchase regularly and contribute steady revenue.",
            "recommendation":
                "Maintain engagement with personalized offers and seasonal promotions."
        },

        "New / Low Engagement": {
            "color": "🟡",
            "description":
                "Customers with relatively low spending or limited purchase history.",
            "recommendation":
                "Encourage additional purchases using welcome offers and targeted marketing."
        },

        "Budget Customer": {
            "color": "🟠",
            "description":
                "Customers who respond strongly to discounts and promotional campaigns.",
            "recommendation":
                "Use coupons, bundle deals and limited-time discounts."
        },

}

    info = segment_info.get(
        segment,
        {
            "color": "⚪",
            "description": "Customer segment information unavailable.",
            "recommendation": "No recommendation available."
        }
    )

    # Professional customer dashboard
    st.markdown("---")
    st.markdown("## Customer Analytics Dashboard")

    # KPI CARDS
    st.markdown("---")
    col1, col2= st.columns(2)

    with col1:
        st.metric("Total Spending", f"${customer['Total_Spending']:,.0f}")

    with col2:
        st.metric("Total Purchases", customer["Total_Purchases"])

    # CUSTOMER DETAILS
    st.markdown("---")
    st.markdown("## Purchasing Behaviour")

    st.markdown(f"""
    <div class="purchase-item"><span>Recency:</span> {customer['Recency']} days</div>
    <div class="purchase-item"><span>Wine Spending:</span> ${customer['MntWines']:,.0f}</div>
    <div class="purchase-item"><span>Meat Spending:</span> ${customer['MntMeatProducts']:,.0f}</div>
    <div class="purchase-item"><span>Fruit Spending:</span> ${customer['MntFruits']:,.0f}</div>
    <div class="purchase-item"><span>Fish Spending:</span> ${customer['MntFishProducts']:,.0f}</div>
    <div class="purchase-item"><span>Sweet Spending:</span> ${customer['MntSweetProducts']:,.0f}</div>
    <div class="purchase-item"><span>Gold Products:</span> ${customer['MntGoldProds']:,.0f}</div>
    """, unsafe_allow_html=True)

    # PURCHASE CHANNELS
    st.markdown("---")
    st.markdown("## Purchase Channels")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Web Purchases",
            customer["NumWebPurchases"]
        )

    with c2:
        st.metric(
            "Catalog Purchases",
            customer["NumCatalogPurchases"]
        )

    with c3:
        st.metric(
            "Store Purchases",
            customer["NumStorePurchases"]
        )

    with c4:
        st.metric(
            "Deals Purchases",
            customer["NumDealsPurchases"]
        )

    # MARKETING RESPONSE
    st.markdown("---")
    st.markdown("## Marketing Engagement")

    m1, m2, m3 = st.columns(3)

    with m1:

        st.metric(
            "Website Visits",
            customer["NumWebVisitsMonth"]
        )

    with m2:

        accepted_campaigns = (
            customer["AcceptedCmp1"] +
            customer["AcceptedCmp2"] +
            customer["AcceptedCmp3"] +
            customer["AcceptedCmp4"] +
            customer["AcceptedCmp5"]
        )

        st.metric(
            "Accepted Campaigns",
            accepted_campaigns
        )

    with m3:

        st.metric(
            "Latest Campaign Response",
            "Yes" if customer["Response"] else "No"
        )

    # SEGMENT DESCRIPTION
    st.markdown("---")
    st.markdown("## Recommended Business Strategy")


    # BUSINESS INSIGHTS
    st.markdown(
        f"""
        <div class="analysis-info">

        <h3>{info['color']} {segment}</h3>

        <p>{info['description']}</p>

        <hr>

        <h4>Business Recommendation</h4>

        <p>{info['recommendation']}</p>

        </div>
        """,
        unsafe_allow_html=True,
    )

    # Display footer
    footer()


