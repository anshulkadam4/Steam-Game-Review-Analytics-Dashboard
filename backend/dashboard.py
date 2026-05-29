from database import create_dataframe
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Steam Review Analytics Dashboard", layout="wide")

st.title("🎮 Steam Review Analytics Dashboard")

app_id = st.text_input("Steam App ID", "1245620")

if not app_id.isdigit():
    st.warning("Please enter a valid Steam App ID")
    st.stop()
review_count = st.slider(
    "Number of Reviews", min_value=100, max_value=5000, value=1000, step=100
)
df = create_dataframe(int(app_id), review_count)

counts = df["sentiment"].value_counts()

col1, col2, col3 = st.columns(3)

col1.metric("Positive", counts.get("Positive", 0))
col2.metric("Negative", counts.get("Negative", 0))
col3.metric("Neutral", counts.get("Neutral", 0))

st.bar_chart(counts)

fig = px.pie(values=counts.values, names=counts.index, title="Sentiment Distribution")

st.plotly_chart(fig)

sentiment_filter = st.selectbox(
    "Filter by Sentiment", ["All", "Positive", "Negative", "Neutral"]
)

filtered_df = df

if sentiment_filter != "All":
    filtered_df = df[df["sentiment"] == sentiment_filter]

st.subheader("Reviews")

st.dataframe(filtered_df)
