import pandas as pd

def apply_filters(df, hotels, segments, meals, country_query, adr_range, date_range, cancel_choice):
    """Apply all dashboard controls to one shared dataframe."""
    out = df.copy()
    if hotels:
        out = out[out["hotel"].isin(hotels)]
    if segments:
        out = out[out["market_segment"].isin(segments)]
    if meals:
        out = out[out["meal"].isin(meals)]
    if country_query.strip():
        out = out[out["country"].astype(str).str.contains(country_query.strip(), case=False, na=False)]
    out = out[out["adr"].between(adr_range[0], adr_range[1])]
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
        out = out[out["arrival_date"].between(start, end)]
    if cancel_choice == "Not canceled":
        out = out[out["is_canceled"] == 0]
    elif cancel_choice == "Canceled":
        out = out[out["is_canceled"] == 1]
    return out
