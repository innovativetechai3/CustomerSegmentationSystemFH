# ******************************************
# Customer Segmentation System
# Give Insight & Visualization of the system
# Business_Insigh.py
# ******************************************

# Import required libraries
import streamlit as st
import pandas as pd
import plotly.express as px

import warnings
warnings.filterwarnings("ignore")

# Reusable UI Functions
from Utilities import (
system_status,
visual_hero,
footer,
show_disclaimer
    )

# Apply common Plotly styling
def style_chart(fig, height=700):

    fig.update_layout(
        height=height,

        title_font=dict(size=28),

        font=dict(
            size=20
        ),

        legend=dict(
            font=dict(size=18)
        ),

        xaxis=dict(
            title_font=dict(size=22),
            tickfont=dict(size=18)
        ),

        yaxis=dict(
            title_font=dict(size=22),
            tickfont=dict(size=18)
        ),

        margin=dict(l=30, r=30, t=50, b=30)
    )

    fig.update_traces(
        textfont=dict(size=18)
    )

    return fig

def show ():

    # Display page hero section
    visual_hero()

    # Display system status
    system_status()

    # Common CSS
    st.markdown("""
       <style>

       .section-title{
           font-size:36px;
           font-weight:700;
           text-align:center;
           margin:20px 0;
       }

       </style>
       """, unsafe_allow_html=True)

    # Load dataset
    @st.cache_data
    def load_dataset():

        return pd.read_csv(
            "CustomerSegmentation_Final.csv"
        )

    try:

        df = load_dataset()

    except Exception as e:

        st.error(
            f"Unable to load CustomerSegmentation_Final.csv\n\n{e}"
        )

        st.stop()

    # Segment names
    segment_names = {

        0: "Budget Customers",

        1: "Regular Customers",

        2: "New/Low Engement Customers",

        3: "VIP Customers",

        4: "Premium Customers"

    }

    df["Segment_Name"] = (
        df["Cluster"]
        .map(segment_names)
    )

    # Feature engineering
    purchase_columns = [

        "NumWebPurchases",

        "NumCatalogPurchases",

        "NumStorePurchases"

    ]

    if "Total_Purchases" not in df.columns:

        df["Total_Purchases"] = (
            df[purchase_columns]
            .sum(axis=1)
        )

    spending_columns = [

        "MntWines",

        "MntFruits",

        "MntMeatProducts",

        "MntFishProducts",

        "MntSweetProducts",

        "MntGoldProds"

    ]

    if "Total_Spending" not in df.columns:

        df["Total_Spending"] = (

            df[spending_columns]

            .sum(axis=1)

        )

    # Executive KPI values
    total_customers = len(df)

    total_revenue = df["Total_Spending"].sum()

    average_income = df["Income"].mean()

    average_spending = df["Total_Spending"].mean()

    average_age = df["Age"].mean()

    average_purchases = df["Total_Purchases"].mean()

    largest_segment = (

        df["Segment_Name"]

        .value_counts()

        .idxmax()

    )

    premium_customers = (

        df[df["Segment_Name"] == "Premium Customers"]

        .shape[0]

    )

    # Executive KPI dashboard
    st.markdown("""
    <div class="section-title">
    
    📊 Executive KPI Dashboard
    
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(

            "👥 Total Customers",

            f"{total_customers:,}"

        )

        st.metric(

            "💎 Premium Customers",

            f"{premium_customers:,}"

        )

    with col2:

        st.metric(

            "💰 Total Revenue",

            f"${total_revenue:,.0f}"

        )

        st.metric(

            "💵 Average Spending",

            f"${average_spending:,.0f}"

        )

    with col3:

        st.metric(

            "🏦 Average Income",

            f"${average_income:,.0f}"

        )

        st.metric(

            "🛒 Average Purchases",

            f"{average_purchases:.1f}"

        )

    st.success(

    f"""
    
    ### Executive Summary
    
    • **{total_customers:,}** customers have been analyzed.
    
    • The business generated approximately **${total_revenue:,.0f}** in customer spending.
    
    • The largest customer segment is **{largest_segment}**.
    
    • Average customer income is **${average_income:,.0f}**.
    
    • Customers spend an average of **${average_spending:,.0f}**.
    
    • The average customer age is **{average_age:.1f} years**.
    
    """

    )

    st.divider()

    # Business analytics visualizations
    st.markdown("""
    <div class="section-title">
    
    📊 Customer Segmentation Analytics
    
    </div>
    """, unsafe_allow_html=True)

    # Customer segment distribution
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🥧 Customer Segment Distribution")

        segment_distribution = (

            df.groupby("Segment_Name")

            .size()

            .reset_index(name="Customers")

        )

        fig = px.pie(

            segment_distribution,

            names="Segment_Name",

            values="Customers",

            hole=0.55,

            color="Segment_Name"

        )
        fig.update_traces(

            textposition="inside",

            textinfo="percent+label",

            textfont_size=18

        )

        style_chart(fig, height=700)

        fig.update_layout(
            showlegend=True
        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    with col2:

        st.subheader("📋 Segment Summary")

        segment_distribution["Percentage"] = (

            segment_distribution["Customers"]

            /

            segment_distribution["Customers"].sum()

            * 100

        ).round(2)

        st.dataframe(

            segment_distribution,

            use_container_width=True,

            hide_index=True

        )

    st.divider()

    # Revenue by segment
    st.subheader("💰 Revenue Generated by Each Customer Segment")

    revenue = (

        df.groupby("Segment_Name")["Total_Spending"]

        .sum()

        .reset_index()

    )

    fig = px.bar(

        revenue,

        x="Segment_Name",

        y="Total_Spending",

        color="Segment_Name",

        text_auto=".2s"

    )
    style_chart(fig, height=700)

    fig.update_layout(
        xaxis_title="Customer Segment",
        yaxis_title="Total Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Average spending
    st.subheader("💵 Average Spending by Segment")

    avg_spending = (

        df.groupby("Segment_Name")["Total_Spending"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        avg_spending,

        x="Segment_Name",

        y="Total_Spending",

        color="Segment_Name",

        text_auto=".2f"

    )

    style_chart(fig, height=700)

    fig.update_layout(
        xaxis_title="Customer Segment",
        yaxis_title="Average Spending"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Average income
    st.subheader("🏦 Average Income by Segment")

    income = (

        df.groupby("Segment_Name")["Income"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        income,

        x="Segment_Name",

        y="Income",

        color="Segment_Name",

        text_auto=".2f"

    )

    style_chart(fig, height=700)

    fig.update_layout(
        xaxis_title="Customer Segment",
        yaxis_title="Average Income"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Age distribution
    st.subheader("🎂 Customer Age Distribution")

    fig = px.histogram(

        df,

        x="Age",

        nbins=25,

        color="Segment_Name"

    )

    style_chart(fig, height=700)

    fig.update_layout(
        xaxis_title="Age",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Purchase analysis
    st.subheader("🛒 Average Purchases by Segment")

    purchase_summary = (

        df.groupby("Segment_Name")["Total_Purchases"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        purchase_summary,

        x="Segment_Name",

        y="Total_Purchases",

        color="Segment_Name",

        text_auto=".2f"

    )

    # Apply common styling
    style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Income vs spending
    st.subheader("📈 Income vs Spending Analysis")

    fig = px.scatter(

        df,

        x="Income",

        y="Total_Spending",

        color="Segment_Name",

        size="Total_Purchases",

        hover_data=[

            "Age",

            "Recency"

        ]

    )

    style_chart(fig, height=800)

    fig.update_layout(
        xaxis_title="Income",
        yaxis_title="Total Spending"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Business summary
    st.markdown("""
    <div class="section-title">
    
    📋 Business Performance Summary
    
    </div>
    """, unsafe_allow_html=True)

    # Segment performance table
    summary = (

        df.groupby("Segment_Name")

        .agg(

            Customers=("Segment_Name", "count"),

            Average_Income=("Income", "mean"),

            Average_Spending=("Total_Spending", "mean"),

            Average_Purchases=("Total_Purchases", "mean"),

            Average_Age=("Age", "mean"),

            Average_Recency=("Recency", "mean")

        )

        .round(2)

        .reset_index()

    )

    st.dataframe(

        summary,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # Highest revenue segment
    revenue = (

        df.groupby("Segment_Name")["Total_Spending"]

        .sum()

        .sort_values(ascending=False)

    )

    top_segment = revenue.index[0]

    top_revenue = revenue.iloc[0]

    largest_customers = (

        df["Segment_Name"]

        .value_counts()

        .idxmax()

    )

    largest_count = (

        df["Segment_Name"]

        .value_counts()

        .max()

    )

    st.success(

    f"""
    
    ## 🏆 Business Highlights
    
    **Highest Revenue Segment**
    
    **{top_segment}**
    
    Generated approximately
    
    ### ${top_revenue:,.0f}
    
    Largest Customer Group
    
    **{largest_customers}**
    
    Total Customers
    
    **{largest_count:,}**
    
    """

    )

    st.divider()

    # Top 10 high value customers
    st.markdown("""
    <div class="section-title">
    
    🌟 Top 10 High-Value Customers
    
    </div>
    """, unsafe_allow_html=True)

    top_customers = (

        df.sort_values(

            by="Total_Spending",

            ascending=False

        )

        .head(10)

    )

    display_columns = [

        "Income",

        "Age",

        "Total_Spending",

        "Total_Purchases",

        "Recency",

        "Segment_Name"

    ]

    st.dataframe(

        top_customers[display_columns],

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # Marketing recommendations
    st.markdown("""
    <div class="section-title">
    
    💡 Marketing Recommendations
    
    </div>
    """, unsafe_allow_html=True)

    recommendations = {

        "Budget Customers":

        """
    • Focus on discount campaigns
    
    • Bundle products
    
    • Promote affordable offers
    
    • Encourage repeat purchases
    
    • Increase engagement through seasonal promotions
    """,

        "Regular Customers":

        """
    • Recommend complementary products
    
    • Build loyalty programs
    
    • Send personalized email campaigns
    
    • Increase purchase frequency
    
    • Reward repeat customers
    """,

        "New/Low Engement Customers":

        """
    • Welcome campaigns
    
    • First purchase discounts
    
    • Product awareness campaigns
    
    • Educational content
    
    • Personalized onboarding
    """,

        "VIP Customers":

        """
    • Exclusive membership benefits
    
    • Early product access
    
    • Personalized shopping experience
    
    • Premium customer service
    
    • Retention-focused rewards
    """,

        "Premium Customers":

        """
    • Luxury product recommendations
    
    • Dedicated account management
    
    • Exclusive invitations
    
    • Premium loyalty rewards
    
    • Relationship marketing
    """

    }

    for segment in summary["Segment_Name"]:

        st.markdown(

            f"""
    
    <div class="recommendation-card">
    
    <h3>{segment}</h3>
    
    <pre style="font-size:18px;white-space:pre-wrap;font-family:inherit;">
    
    {recommendations.get(segment,'No recommendation available.')}
    
    </pre>
    
    </div>
    
    """,

            unsafe_allow_html=True

        )

    st.divider()

    # Download report
    st.markdown("""
    <div class="section-title">
    
    📥 Download Business Report
    
    </div>
    """, unsafe_allow_html=True)

    report = summary.copy()

    csv = report.to_csv(index=False)

    st.download_button(

        label="⬇ Download Business Summary Report",

        data=csv,

        file_name="Business_Insights_Report.csv",

        mime="text/csv"

    )

    st.divider()

    # Executive business insights
    st.markdown("""
    <div class="section-title">
    
    🎯 Executive Business Insights
    
    </div>
    """, unsafe_allow_html=True)

    highest_income_segment = (

        df.groupby("Segment_Name")["Income"]

        .mean()

        .idxmax()

    )

    highest_spending_segment = (

        df.groupby("Segment_Name")["Total_Spending"]

        .mean()

        .idxmax()

    )

    highest_purchase_segment = (

        df.groupby("Segment_Name")["Total_Purchases"]

        .mean()

        .idxmax()

    )

    youngest_segment = (

        df.groupby("Segment_Name")["Age"]

        .mean()

        .idxmin()

    )

    oldest_segment = (

        df.groupby("Segment_Name")["Age"]

        .mean()

        .idxmax()

    )

    st.markdown(f"""
    <div class="analysis-info">
    
    <h3>Business Intelligence Summary</h3>
    
    <p>
    
    <b>Highest Average Income:</b>
    {highest_income_segment}
    
    </p>
    
    <hr>
    
    <p>
    
    <b>Highest Customer Spending:</b>
    {highest_spending_segment}
    
    </p>
    
    <hr>
    
    <p>
    
    <b>Most Active Buyers:</b>
    {highest_purchase_segment}
    
    </p>
    
    <hr>
    
    <p>
    
    <b>Youngest Customer Segment:</b>
    {youngest_segment}
    
    </p>
    
    <hr>
    
    <p>
    
    <b>Oldest Customer Segment:</b>
    {oldest_segment}
    
    </p>
    
    </div>
    
    """, unsafe_allow_html=True)

    st.divider()

    # Strategic business recommendations
    st.markdown("""
    <div class="section-title">
    
    🚀 Strategic Business Recommendations
    
    </div>
    """, unsafe_allow_html=True)

    strategies = [

        "Increase marketing investment toward the highest-value customer segments.",

        "Introduce loyalty and rewards programs to improve customer retention.",

        "Use personalized recommendations to increase average purchase value.",

        "Identify low-engagement customers and launch re-engagement campaigns.",

        "Promote premium products to customers with high purchasing power.",

        "Improve digital marketing for customers with frequent web purchases.",

        "Cross-sell products based on purchasing behaviour.",

        "Monitor customer recency to reduce churn risk.",

        "Analyze campaign response rates for future marketing optimization.",

        "Continue monitoring customer segmentation to support business growth."

    ]

    for item in strategies:

        st.markdown(f"""
    <div class="benefit-card">
    
    ✅ {item}
    
    </div>
    
    """, unsafe_allow_html=True)

    st.divider()

    # Disclaimer
    show_disclaimer()

    st.markdown("""
    <div class="warning-card">
    
    <div class="warning-icon">
    
    ⚠️
    
    </div>
    
    <div class="warning-text">
    
    This dashboard provides business intelligence based on historical customer data.
    The generated insights should support managerial decision-making and should
    not replace professional business judgment.
    
    </div>
    
    </div>
    
    """, unsafe_allow_html=True)

    # Display footer
    footer()