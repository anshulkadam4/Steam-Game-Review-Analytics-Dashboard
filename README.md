# Steam Game Review Analytics Dashboard

## Overview

Steam hosts millions of user reviews across thousands of games. While Steam provides an overall rating, it does not provide detailed insights into player sentiment, review trends, or the major topics players discuss.

This project uses the Steam Public Reviews API to collect game reviews, perform sentiment analysis using VADER, discover topics using TF-IDF and K-Means clustering, and visualize the results through an interactive Streamlit dashboard.

---

## Features

### Review Collection
- Fetches reviews directly from the Steam Public API
- Supports dynamic game selection using Steam App IDs
- Uses cursor-based pagination to collect thousands of reviews

### Sentiment Analysis
- VADER-based sentiment classification
- Categorizes reviews as:
  - Positive
  - Neutral
  - Negative
- Displays sentiment distribution and metrics

### Trend Analysis
- Review activity over time
- Sentiment trends over time
- Interactive Plotly visualizations

### Topic Clustering
- TF-IDF vectorization of review text
- K-Means clustering for grouping similar reviews
- Extraction of representative keywords for each topic

### Interactive Dashboard
- Streamlit-based UI
- Dynamic Steam App ID input
- Adjustable review count
- Sentiment filtering
- Interactive charts and tables

---

## Tech Stack

### Backend
- Python

### Data Processing
- Pandas
- NumPy

### Natural Language Processing
- NLTK (VADER Sentiment Analyzer)
- Scikit-learn
  - TF-IDF Vectorizer
  - K-Means Clustering

### Visualization
- Streamlit
- Plotly

### Data Source
- Steam Public Reviews API

---

## Project Structure

```text
Steam-Game-Review-Analytics-Dashboard/
│
├── backend/
│   ├── steam_api.py
│   ├── sentiment.py
│   ├── topic_model.py
│   ├── database.py
│   └── dashboard.py
│
├── requirements.txt
└── README.md
```

---

## How It Works

1. User enters a Steam App ID.
2. Reviews are fetched from the Steam API.
3. Reviews are converted into a structured DataFrame.
4. VADER performs sentiment analysis.
5. TF-IDF converts review text into numerical vectors.
6. K-Means clusters similar reviews into topics.
7. Results are displayed through interactive charts and tables.

---

## Dashboard Components

### Sentiment Distribution
Displays the proportion of positive, neutral, and negative reviews.

### Review Activity Trend
Shows how review volume changes over time.

### Sentiment Trend
Tracks average sentiment across review dates.

### Topic Clusters
Displays keywords extracted from clustered reviews.

### Review Explorer
Allows filtering reviews by sentiment.

---

## Example Topic Clusters

```text
Cluster 1:
boss, combat, build, weapon, difficulty

Cluster 2:
fps, lag, stutter, crash, optimization

Cluster 3:
dlc, expansion, content, shadow, erdtree

Cluster 4:
multiplayer, invasion, coop, online, friends
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Steam-Game-Review-Analytics-Dashboard.git
cd Steam-Game-Review-Analytics-Dashboard
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Dashboard

```bash
streamlit run backend/dashboard.py
```

---

## Future Improvements

- BERT/RoBERTa-based sentiment analysis
- Word cloud generation
- Automatic topic naming
- SQLite/PostgreSQL integration
- Dashboard deployment
- Review summarization using LLMs

---

## Learning Outcomes

This project demonstrates:

- API Integration
- Data Processing Pipelines
- Sentiment Analysis
- Topic Modeling
- Machine Learning with Scikit-learn
- Data Visualization
- Interactive Dashboard Development
- Natural Language Processing

---

## Screenshots

<img width="1919" height="1199" alt="image" src="https://github.com/user-attachments/assets/9a24d470-3bb7-4133-a47f-068f667dcc7d" />
<img width="1919" height="1199" alt="image" src="https://github.com/user-attachments/assets/a17e3b2a-6114-494c-af2e-50b950191d0f" />
<img width="1919" height="1199" alt="image" src="https://github.com/user-attachments/assets/758a1e2c-70d1-4b78-8952-5a878df6239d" />
<img width="1916" height="1199" alt="image" src="https://github.com/user-attachments/assets/fa81a29d-616e-48cb-9d28-60a8cdb3c5c4" />

---

## Author
- Anshul Suhas Kadam
- Developed as a Natural Language Processing and Data Analytics project using the Steam Reviews API.
---
