import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
from filters import apply_filters
from charts import render_all_charts

st.set_page_config(page_title="Hotel Booking Insights", page_icon="🏨", layout="wide")
st.markdown("""
<style>
.main {background:#f6f8fc;}
[data-testid="stMetric"] {background:white;padding:16px;border-radius:12px;border:1px solid #e7ebf3;}
.block-container {padding-top:1.5rem;}
</style>
""", unsafe_allow_html=True)

st.title("🏨 Hotel Booking Insights")
st.caption("An interactive exploratory data analysis dashboard for hotel reservation patterns, guest behaviour and pricing.")

DATA_DIR = Path(__file__).parent / "data"
official_path = DATA_DIR / "hotel_bookings.csv"
sample_path = DATA_DIR / "hotel_bookings_sample.csv"
data_path = official_path if official_path.exists() else sample_path

@st.cache_data
def load_data(path):
    data = pd.read_csv(path)
    data.columns = data.columns.str.strip()
    data["arrival_date"] = pd.to_datetime(
        data["arrival_date_year"].astype(str) + "-" +
        data["arrival_date_month"].astype(str) + "-" +
        data["arrival_date_day_of_month"].astype(str),
        format="%Y-%B-%d", errors="coerce"
    )
    data["total_nights"] = data["stays_in_weekend_nights"].fillna(0) + data["stays_in_week_nights"].fillna(0)
    data["total_guests"] = data[["adults","children","babies"]].fillna(0).sum(axis=1)
    data["booking_status"] = data["is_canceled"].map({0:"Not canceled",1:"Canceled"}).fillna("Unknown")
    return data

df_raw = load_data(str(data_path))
if data_path.name == "hotel_bookings_sample.csv":
    st.warning("You are viewing the included synthetic starter sample (1,505 rows), not the original research dataset. Before submission, download the original Hotel Booking Demand CSV, save it as data/hotel_bookings.csv, and restart the app.")
else:
    st.success("Original Hotel Booking Demand dataset detected.")

# Clean data for analysis; preserve raw row count for transparency.
df = df_raw.copy()
missing_before = int(df.isna().sum().sum())
duplicates_before = int(df.duplicated().sum())
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())
for col in df.select_dtypes(include="object").columns:
    if col != "arrival_date_month":
        mode = df[col].mode(dropna=True)
        if not mode.empty:
            df[col] = df[col].fillna(mode.iloc[0])
df = df.drop_duplicates().copy()

st.sidebar.header("🔎 Dashboard Filters")
st.sidebar.caption("All filters apply to every chart.")
hotel_options = sorted(df["hotel"].dropna().unique().tolist())
hotels = st.sidebar.multiselect("Hotel type", hotel_options, default=hotel_options)
segment_options = sorted(df["market_segment"].dropna().unique().tolist())
segments = st.sidebar.multiselect("Market segment", segment_options, default=segment_options)
meal_options = sorted(df["meal"].dropna().unique().tolist())
meals = st.sidebar.multiselect("Meal plan", meal_options, default=meal_options)
country_query = st.sidebar.text_input("Search country (keyword)", "")
adr_min, adr_max = float(df["adr"].min()), float(df["adr"].max())
adr_range = st.sidebar.slider("Average daily rate (€)", min_value=float(np.floor(adr_min)), max_value=float(np.ceil(adr_max)), value=(float(np.floor(adr_min)), float(np.ceil(adr_max))))
date_min, date_max = df["arrival_date"].min().date(), df["arrival_date"].max().date()
date_range = st.sidebar.date_input("Arrival date range", value=(date_min,date_max), min_value=date_min, max_value=date_max)
cancel_choice = st.sidebar.selectbox("Booking status", ["All","Not canceled","Canceled"])
if st.sidebar.button("↺ Reset filters"):
    st.rerun()

filtered = apply_filters(df, hotels, segments, meals, country_query, adr_range, date_range, cancel_choice)
if filtered.empty:
    st.error("No records match these filters. Adjust or reset the filters.")
    st.stop()

total = len(filtered)
cancel_rate = filtered["is_canceled"].mean()*100
avg_adr = filtered["adr"].mean()
avg_stay = filtered["total_nights"].mean()
c1,c2,c3,c4 = st.columns(4)
c1.metric("Bookings", f"{total:,}")
c2.metric("Cancellation rate", f"{cancel_rate:.1f}%")
c3.metric("Average daily rate", f"€{avg_adr:,.2f}")
c4.metric("Average stay", f"{avg_stay:.1f} nights")

st.markdown("---")
st.subheader("📊 Explore booking patterns")
st.caption(f"Showing {total:,} filtered records. Cleaning: {duplicates_before:,} duplicate rows removed; {missing_before:,} missing cells imputed in the analysis copy.")
render_all_charts(filtered)

with st.expander("Data preview and cleaning summary"):
    st.write("Filtered data preview")
    st.dataframe(filtered.head(100), use_container_width=True)
    summary = pd.DataFrame({"Metric":["Original rows","Rows after duplicate removal","Duplicate rows removed","Missing cells before imputation"],"Value":[len(df_raw),len(df),duplicates_before,missing_before]})
    st.table(summary)
    st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_hotel_bookings.csv", "text/csv")

st.markdown("---")
st.caption("Course project: Exploratory Data Analysis | Built with Python, Pandas, NumPy, Matplotlib, Seaborn and Streamlit.")
