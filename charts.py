import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import streamlit as st

sns.set_theme(style="whitegrid", palette="deep")
def show(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

def render_all_charts(df):
    # 1 Pie chart
    st.markdown("#### 1. Booking share by hotel type")
    counts = df["hotel"].value_counts()
    fig, ax = plt.subplots(figsize=(6,4))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Share of bookings by hotel type")
    show(fig)

    # 2 Histogram
    st.markdown("#### 2. Lead-time distribution")
    fig, ax = plt.subplots(figsize=(8,4))
    sns.histplot(data=df, x="lead_time", bins=30, kde=True, ax=ax, color="#2878B5")
    ax.set(title="Distribution of booking lead time", xlabel="Lead time (days)", ylabel="Number of bookings")
    show(fig)

    # 3 Line chart
    st.markdown("#### 3. Monthly booking trend")
    monthly = df.dropna(subset=["arrival_date"]).groupby(pd.Grouper(key="arrival_date",freq="MS")).size().reset_index(name="bookings")
    fig, ax = plt.subplots(figsize=(9,4))
    sns.lineplot(data=monthly, x="arrival_date", y="bookings", marker="o", ax=ax)
    ax.set(title="Bookings over time", xlabel="Arrival month", ylabel="Bookings")
    ax.tick_params(axis="x", rotation=30)
    show(fig)

    # 4 Bar chart
    st.markdown("#### 4. Average daily rate by market segment")
    segment = df.groupby("market_segment", as_index=False)["adr"].mean().sort_values("adr", ascending=False)
    fig, ax = plt.subplots(figsize=(8,4))
    sns.barplot(data=segment, x="market_segment", y="adr", ax=ax)
    ax.set(title="Average daily rate by market segment", xlabel="Market segment", ylabel="Average daily rate (€)")
    ax.tick_params(axis="x", rotation=25)
    show(fig)

    # 5 Scatter plot
    st.markdown("#### 5. Lead time vs daily rate")
    sample = df.sample(min(len(df),2500), random_state=42)
    fig, ax = plt.subplots(figsize=(8,4))
    sns.scatterplot(data=sample, x="lead_time", y="adr", hue="hotel", alpha=.55, ax=ax)
    ax.set(title="Relationship between lead time and daily rate", xlabel="Lead time (days)", ylabel="Average daily rate (€)")
    show(fig)

    # 6 Box plot
    st.markdown("#### 6. Daily-rate spread by hotel type")
    fig, ax = plt.subplots(figsize=(7,4))
    sns.boxplot(data=df, x="hotel", y="adr", ax=ax)
    ax.set(title="Average daily rate distribution", xlabel="Hotel type", ylabel="Average daily rate (€)")
    show(fig)

    # 7 Heatmap
    st.markdown("#### 7. Numerical feature correlation")
    numeric = df.select_dtypes(include=np.number).select_dtypes(exclude="bool")
    cols = [c for c in ["lead_time","stays_in_weekend_nights","stays_in_week_nights","adults","children","adr","total_nights","total_guests","is_canceled","total_of_special_requests"] if c in numeric.columns]
    corr = numeric[cols].corr()
    fig, ax = plt.subplots(figsize=(9,6))
    sns.heatmap(corr, cmap="vlag", center=0, annot=True, fmt=".2f", ax=ax)
    ax.set_title("Correlation heatmap of selected numerical features")
    show(fig)

    # 8 Area chart
    st.markdown("#### 8. Cumulative bookings over time")
    area = df.dropna(subset=["arrival_date"]).groupby(pd.Grouper(key="arrival_date",freq="MS")).size().sort_index().cumsum()
    fig, ax = plt.subplots(figsize=(9,4))
    ax.fill_between(area.index, area.values, alpha=.35)
    ax.plot(area.index, area.values, linewidth=2)
    ax.set(title="Cumulative bookings by arrival month", xlabel="Arrival month", ylabel="Cumulative bookings")
    ax.tick_params(axis="x", rotation=30)
    show(fig)

    # 9 Count plot
    st.markdown("#### 9. Booking count by customer type")
    fig, ax = plt.subplots(figsize=(8,4))
    order = df["customer_type"].value_counts().index
    sns.countplot(data=df, x="customer_type", order=order, ax=ax)
    ax.set(title="Bookings by customer type", xlabel="Customer type", ylabel="Number of bookings")
    ax.tick_params(axis="x", rotation=20)
    show(fig)

    # 10 Violin plot
    st.markdown("#### 10. Daily-rate density by hotel type")
    plot_df = df.sample(min(len(df),4000), random_state=7)
    fig, ax = plt.subplots(figsize=(7,4))
    sns.violinplot(data=plot_df, x="hotel", y="adr", inner="quartile", cut=0, ax=ax)
    ax.set(title="Daily-rate distribution and density", xlabel="Hotel type", ylabel="Average daily rate (€)")
    show(fig)
