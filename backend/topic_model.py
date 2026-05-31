from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans


def extract_topics(df, n_clusters=4, n_words=5):

    reviews = df["review"].astype(str)

    vectorizer = TfidfVectorizer(stop_words="english", max_features=1000)

    X = vectorizer.fit_transform(reviews)

    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)

    kmeans.fit(X)

    feature_names = vectorizer.get_feature_names_out()

    topics = []

    for cluster_idx in range(n_clusters):
        center = kmeans.cluster_centers_[cluster_idx]

        top_indices = center.argsort()[-n_words:][::-1]

        top_words = [feature_names[i] for i in top_indices]

        topics.append(top_words)

    return topics
