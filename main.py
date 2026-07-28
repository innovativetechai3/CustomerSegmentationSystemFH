# ***************************************
# Customer Segmentation System
# Customer Segmentation Training Pipeline
# main.py
# ***************************************
import joblib
import pandas as pd
import seaborn as sns
from pathlib import Path
import matplotlib.pyplot as plt
from datetime import datetime

from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.metrics import silhouette_score

from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler,
    MinMaxScaler
)

import warnings
warnings.filterwarnings("ignore")

# Project Paths
BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "marketing_campaignFH.csv"

# Load Dataset
df = pd.read_csv(DATA_FILE, sep="\t")
pd.set_option("display.max_columns",None)
print(df.head())
print(df.tail())
print(df.shape)
df.info()
print(df.describe())

#*************************** Data Cleaning

# Remove duplicate customers
df.drop_duplicates(inplace=True)

# Fill missing income values
df["Income"] = df["Income"].fillna(df["Income"].median())

# Convert joining date
df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    dayfirst=True
)

print("Cleaning Completed.")

# Feature Engineering
print("\nCreating New Features...")

today = datetime.now()

# Customer Age
df["Age"] = today.year - df["Year_Birth"]

# Number of Children
df["Children"] = df["Kidhome"] + df["Teenhome"]

# Family Size
df["Family_Size"] = df["Children"] + 1

# Customer Tenure (Days)
df["Customer_Tenure"] = (
    today - df["Dt_Customer"]
).dt.days

# Total Spending
df["Total_Spending"] = (

    df["MntWines"] +
    df["MntFruits"] +
    df["MntMeatProducts"] +
    df["MntFishProducts"] +
    df["MntSweetProducts"] +
    df["MntGoldProds"]

)

# Total Purchases
df["Total_Purchases"] = (

    df["NumWebPurchases"] +
    df["NumCatalogPurchases"] +
    df["NumStorePurchases"] +
    df["NumDealsPurchases"]

)

print("Feature Engineering Completed.")

# Feature Selection
FEATURES = [

    "Income",
    "Age",
    "Recency",

    "Children",
    "Family_Size",

    "Customer_Tenure",

    "Total_Spending",
    "Total_Purchases",

    "NumWebPurchases",
    "NumCatalogPurchases",
    "NumStorePurchases",
    "NumDealsPurchases",
    "NumWebVisitsMonth",

    "Education",
    "Marital_Status"

]

X = df[FEATURES].copy()

print("\nTraining Features :", len(FEATURES))
print(FEATURES)

# Separate Numerical & Categorical Features
numeric_features = [

    "Income",
    "Age",
    "Recency",

    "Children",
    "Family_Size",

    "Customer_Tenure",

    "Total_Spending",
    "Total_Purchases",

    "NumWebPurchases",
    "NumCatalogPurchases",
    "NumStorePurchases",
    "NumDealsPurchases",
    "NumWebVisitsMonth"

]

categorical_features = [

    "Education",
    "Marital_Status"

]

# Preprocessing
preprocessor = ColumnTransformer(

    transformers=[

        (

            "num",
            StandardScaler(),
            numeric_features

        ),

        (

            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features

        )

    ]

)

print("\nScaling & Encoding Features...")

X_processed = preprocessor.fit_transform(X)

print("Processed Shape :", X_processed.shape)

# Save Preprocessor
joblib.dump(
    preprocessor,
    BASE_DIR / "customer_scaler.pkl"
)

# Save original input columns
joblib.dump(
    FEATURES,
    BASE_DIR / "customer_columns.pkl"
)

print("\nPreprocessor Saved Successfully")
print("KMEANS CLUSTERING")


# Elbow Method
print("\nRunning Elbow Method...")

inertia = []

K = range(2, 11)

for k in K:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        init="k-means++",
        n_init=20,
        max_iter=500
    )

    model.fit(X_processed)

    inertia.append(model.inertia_)

# Plot Elbow Curve
fig = plt.figure(figsize=(8,5))

# Window title
fig.canvas.manager.set_window_title(
    "Elbow Method - Customer Segmentation System"
)

plt.plot(
    K,
    inertia,
    marker="o",
    linewidth=2,
    color="#2563EB"
)

plt.title(
    "Elbow Method",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")

plt.xticks(K)

plt.grid(True)

plt.tight_layout()

plt.show()

# Silhouette Score
print("Silhouette Scores")

scores = []

for k in range(2,11):

    km = KMeans(
        n_clusters=k,
        random_state=42,
        init="k-means++",
        n_init=20,
        max_iter=500
    )

    labels = km.fit_predict(X_processed)

    score = silhouette_score(
        X_processed,
        labels
    )

    scores.append(score)

    print(f"K = {k}   --->   {score:.4f}")

best_score = max(scores)

best_k = scores.index(best_score) + 2

print("\nHighest Silhouette Score :", round(best_score,4))
print("Suggested K :", best_k)

# Final Model
# (Fixed 5 Clusters)
print("Training Final Model (5 Clusters)")

kmeans = KMeans(

    n_clusters=5,
    random_state=42,
    init="k-means++",
    n_init=50,
    max_iter=1000

)

df["Cluster"] = kmeans.fit_predict(
    X_processed
)

print("\nTraining Completed Successfully.")

# Save Model
joblib.dump(

    kmeans,
    BASE_DIR / "customer_segmentation.pkl"

)

print("\nModel Saved")

print("customer_segmentation.pkl")

# Cluster Distribution
print("Cluster Distribution")

cluster_counts = df["Cluster"].value_counts().sort_index()

print(cluster_counts)

# Cluster Centers
print("Cluster Centers Shape")

print(kmeans.cluster_centers_.shape)

# Average Distance (Inertia)
print("\nModel Inertia :", round(kmeans.inertia_,2))

# Save Cluster Labels
df.to_csv(
    BASE_DIR / "CustomerSegmentation_Clusters.csv",
    index=False
)

print("\nTemporary Cluster File Saved")

print("CustomerSegmentation_Clusters.csv")

# Cluster Profiling & Business Segment Mapping
print("CLUSTER PROFILING")

# Cluster Profile
cluster_profile = df.groupby("Cluster")[

    [
        "Income",
        "Age",
        "Recency",
        "Customer_Tenure",
        "Total_Spending",
        "Total_Purchases",
        "Children",
        "Family_Size"
    ]

].mean().round(2)

print(cluster_profile)

# Normalize Cluster Metrics
score_columns = [

    "Income",
    "Total_Spending",
    "Total_Purchases",
    "Customer_Tenure",
    "Recency"

]

scaler = MinMaxScaler()

normalized = pd.DataFrame(

    scaler.fit_transform(cluster_profile[score_columns]),

    columns=score_columns,

    index=cluster_profile.index

)

# Customer Value Score

cluster_profile["Value_Score"] = (

      normalized["Income"] * 0.30
    + normalized["Total_Spending"] * 0.35
    + normalized["Total_Purchases"] * 0.20
    + normalized["Customer_Tenure"] * 0.10
    + (1 - normalized["Recency"]) * 0.05

)

cluster_profile = cluster_profile.sort_values(
    by="Value_Score"
)

print("Customer Value Ranking")

print(cluster_profile[["Value_Score"]])

# Business Segment Names
business_segments = [

    "Budget Customer",
    "Regular Customer",
    "New / Low Engagement Customer",
    "Regular Customer",
    "VIP Customer",
    "Premium Customer"
]

segment_mapping = {}

for cluster_id, segment_name in zip(

    cluster_profile.index,
    business_segments

):

    segment_mapping[cluster_id] = segment_name

print("Cluster Mapping")

for cluster, name in segment_mapping.items():

    print(f"Cluster {cluster} ---> {name}")

# Save Mapping
joblib.dump(

    segment_mapping,
    BASE_DIR / "customer_segment_mapping.pkl"

)

print("\n customer_segment_mapping.pkl saved")

# Assign Customer Segments
df["Customer_Segment"] = df["Cluster"].map(
    segment_mapping
)

print("Customer Segment Distribution")

print(df["Customer_Segment"].value_counts())

# Segment Summary
segment_summary = df.groupby("Customer_Segment")[

    [
        "Income",
        "Age",
        "Recency",
        "Customer_Tenure",
        "Total_Spending",
        "Total_Purchases",
        "Children",
        "Family_Size"
    ]

].mean().round(2)

print("Segment Summary")

print(segment_summary)

# Export Final Dataset
OUTPUT_FILE = BASE_DIR / "CustomerSegmentation_Final.csv"

df.to_csv(

    OUTPUT_FILE,
    index=False

)

print("\n CustomerSegmentation_Final.csv saved")

# Preview
print(df.head())

print("\nFinal Shape :", df.shape)

print("Total Segments :", df["Customer_Segment"].nunique())

# Visualizations & Final Report
print("GENERATING VISUALIZATIONS")

# Plot Style
plt.style.use("ggplot")

# Color Palette
palette = {
    "Budget Customer": "#1f77b4",
    "Regular Customer": "#2ca02c",
    "New / Low Engagement Customer": "#ff7f0e",
    "Regular Customer": "#2ca02c",
    "VIP Customer": "#d62728",
    "Premium Customer": "#9467bd"
}

# Visualization 1 -  Customer Segment Distribution
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Customer Segment Distribution - Customer Segmentation System"
)

sns.countplot(
    data=df,
    x="Customer_Segment",
    order=df["Customer_Segment"].value_counts().index,
    palette=palette
)

plt.title("Customer Segment Distribution", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 2 - Income vs Spending
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Income vs Total Spending - Customer Segmentation System"
)

sns.scatterplot(
    data=df,
    x="Income",
    y="Total_Spending",
    hue="Customer_Segment",
    palette=palette,
    s=80
)

plt.title("Income vs Total Spending", fontsize=16)
plt.xlabel("Income")
plt.ylabel("Total Spending")
plt.tight_layout()
plt.show()

# Visualization 3 - Spending by Segment
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Total Spending by Segment - Customer Segmentation System"
)

sns.boxplot(
    data=df,
    x="Customer_Segment",
    y="Total_Spending",
    palette=palette
)

plt.title("Total Spending by Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Total Spending")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 4 - Purchases by Segment
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Total Purchases by Segment - Customer Segmentation System"
)

sns.boxplot(
    data=df,
    x="Customer_Segment",
    y="Total_Purchases",
    palette=palette
)

plt.title("Total Purchases by Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Total Purchases")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 5 - Income Distribution
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Income Distribution - Customer Segmentation System"
)

sns.boxplot(
    data=df,
    x="Customer_Segment",
    y="Income",
    palette=palette
)

plt.title("Income Distribution", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Income")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 6 - Customer Age

fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Customer Age by Segment - Customer Segmentation System"
)

sns.boxplot(
    data=df,
    x="Customer_Segment",
    y="Age",
    palette=palette
)

plt.title("Customer Age by Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Age")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 7 - Recency
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Recency by Segment - Customer Segmentation System"
)

sns.boxplot(
    data=df,
    x="Customer_Segment",
    y="Recency",
    palette=palette
)

plt.title("Recency by Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Recency")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 8 - Customer Tenure
fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Customer Tenure by Segment - Customer Segmentation System"
)

sns.boxplot(
    data=df,
    x="Customer_Segment",
    y="Customer_Tenure",
    palette=palette
)

plt.title("Customer Tenure by Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Customer Tenure")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Visualization 9 - Correlation Heatmap
fig = plt.figure(figsize=(12,8))

# Window title
fig.canvas.manager.set_window_title(
    "Feature Correlation Heatmap - Customer Segmentation System"
)

corr = df[[
    "Income",
    "Age",
    "Recency",
    "Customer_Tenure",
    "Total_Spending",
    "Total_Purchases"
]].corr()

sns.heatmap(
    corr,
    annot=True,
    cmap="Blues",
    fmt=".2f"
)

plt.title("Feature Correlation", fontsize=16)
plt.tight_layout()
plt.show()

# Visualization 10 - Average Spending per Segment
avg_spending = (
    df.groupby("Customer_Segment")["Total_Spending"]
      .mean()
      .sort_values()
)

fig = plt.figure(figsize=(10,6))

# Window title
fig.canvas.manager.set_window_title(
    "Average Spending by Customer Segment - Customer Segmentation System"
)

avg_spending.plot(
    kind="bar",
    color=[
        palette[x]
        for x in avg_spending.index
    ]
)

plt.title("Average Spending by Customer Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Average Spending")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Final Summary
print("CUSTOMER SEGMENTATION MODEL COMPLETED SUCCESSFULLY")

print(f"\nTotal Customers      : {len(df):,}")
print(f"Total Features       : {len(FEATURES)}")
print(f"Clusters Created     : {df['Cluster'].nunique()}")
print(f"Business Segments    : {df['Customer_Segment'].nunique()}")

print("\nGenerated Files")
print("----------------------------")
print(" customer_segmentation.pkl")
print(" customer_scaler.pkl")
print(" customer_columns.pkl")
print(" customer_segment_mapping.pkl")
print(" CustomerSegmentation_Final.csv")

print("\nBusiness Segments")
print("----------------------------")

for segment in sorted(df["Customer_Segment"].unique()):
    count = len(df[df["Customer_Segment"] == segment])
    print(f"{segment:<28} : {count}")

print("\nProject Training Completed Successfully.")