from database import create_dataframe
from topic_model import extract_topics
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Steam Review Analytics Dashboard", layout="wide")

st.title("🎮 Steam Review Analytics Dashboard")

app_id = st.text_input("Steam App ID", "1245620")
if not app_id.isdigit():
    st.warning("Please enter a valid Steam App ID")
    st.stop()

st.subheader(f"Steam App ID: {app_id}")
review_count = st.slider(
    "Number of Reviews", min_value=100, max_value=5000, value=1000, step=100
)
df = create_dataframe(int(app_id), review_count)
if df.empty:
    st.warning(
        "No reviews were returned for this App ID. Check the ID or try again later."
    )
    st.stop()

cluster_count = st.slider("Number of Topics", min_value=2, max_value=10, value=4)
topics = extract_topics(df, n_clusters=cluster_count)
st.subheader("Topic Clusters")

topic_rows = []

for i, topic in enumerate(topics):
    topic_rows.append({"Cluster": f"Topic {i + 1}", "Keywords": ", ".join(topic)})

topic_df = pd.DataFrame(topic_rows)

st.dataframe(topic_df)
df["day"] = df["date"].dt.date
daily_reviews = df.groupby("day").size().reset_index(name="review_count")
trend_fig = px.line(
    daily_reviews, x="day", y="review_count", title="Review Activity Over Time"
)

st.plotly_chart(trend_fig)
sentiment_map = {"Positive": 1, "Neutral": 0, "Negative": -1}
df["sentiment_score"] = df["sentiment"].map(sentiment_map)
daily_sentiment = df.groupby("day")["sentiment_score"].mean().reset_index()
sentiment_fig = px.line(
    daily_sentiment, x="day", y="sentiment_score", title="Average Sentiment Over Time"
)

st.plotly_chart(sentiment_fig)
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
