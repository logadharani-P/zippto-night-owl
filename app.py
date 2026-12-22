import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", layout="wide")
st.title("Zippto Night Owl")

@st.cache_data
def load():
    return pd.read_parquet("dashboard.parquet")

df = load()

for col, label in [("city", "City"), ("hour_band", "Hour band"),
                   ("week", "Week"), ("grp", "Experiment group")]:
    pick = st.sidebar.multiselect(label, sorted(df[col].dropna().unique()))
    if pick:
        df = df[df[col].isin(pick)]

if df.empty:
    st.warning("No orders for these filters.")
    st.stop()

users = df.groupby("customer_id").size()
done = df.dropna(subset=["taken", "promised"])

a, b, c = st.columns(3)
a.metric("Delivered orders", f"{len(df):,}")
b.metric("GMV", f"₹{df.gmv.sum():,.0f}")
c.metric("AOV", f"₹{df.gmv.mean():,.2f}")
d, e, f = st.columns(3)
d.metric("Margin per order", f"₹{df.margin.mean():,.2f}")
e.metric("Repeat rate (2+ orders)", f"{(users >= 2).mean():.2%}")
f.metric("On-time", f"{(done.taken <= done.promised).mean():.2%}")

st.subheader("Orders by week")
st.bar_chart(df.groupby("week").size())
st.subheader("Margin per order by week")
st.line_chart(df.groupby("week").margin.mean())
st.caption("Week 1 starts 3 Aug 2026. Night delivery launched in week 9. "
           "Night margin includes store cost; refunds are not deducted.")

st.subheader("Drill down: city, store, orders")
city = st.selectbox("City to open", sorted(df.city.unique()))
x = df[df.city == city]
st.dataframe(x.groupby("store_id").agg(
    orders=("order_id", "size"), gmv=("gmv", "sum"),
    aov=("gmv", "mean"), margin_per_order=("margin", "mean")))
store = st.selectbox("Store to open", sorted(x.store_id.unique()))
st.dataframe(x[x.store_id == store].head(500))
