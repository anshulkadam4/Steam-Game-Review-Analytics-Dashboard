from steam_api import get_reviews
from sentiment import get_sentiment
import pandas as pd
from datetime import datetime
import streamlit as st


@st.cache_data
def create_dataframe(app_id, total_reviews):

    reviews = get_reviews(app_id, total_reviews)

    rows = []

    for r in reviews:
        rows.append(
            {
                "review": r["review"],
                "sentiment": get_sentiment(r["review"]),
                "playtime": r["author"]["playtime_forever"],
                "recommended": r["voted_up"],
                "date": datetime.fromtimestamp(r["timestamp_created"]),
            }
        )

    return pd.DataFrame(rows)
