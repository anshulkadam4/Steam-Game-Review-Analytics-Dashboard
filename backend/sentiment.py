import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download("vader_lexicon")
sia = SentimentIntensityAnalyzer()


def get_sentiment(text):
    score = sia.polarity_scores(text)
    compund = score["compound"]
    if compund >= 0.05:
        return "Positive"
    elif compund <= -0.05:
        return "Negative"
    else:
        return "Neutral"
