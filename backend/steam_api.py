import json

import requests


def get_reviews(app_id, total_reviews=1000):

    reviews = []
    cursor = "*"

    while len(reviews) < total_reviews:
        input_json = {
            "appid": int(app_id),
            "filter": 1,  # Recent reviews support cursor pagination.
            "languages": ["english"],
            "num_per_page": 100,
            "cursor": cursor,
            "review_type": 0,
            "purchase_type": 1,
        }

        response = requests.get(
            "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/",
            params={"input_json": json.dumps(input_json)},
            timeout=20,
        )
        response.raise_for_status()

        data = response.json()
        # Steam may wrap service responses under "response".
        result = data.get("response", data)
        page_reviews = result.get("reviews", [])

        reviews.extend(page_reviews)

        next_cursor = result.get("cursor")

        if not page_reviews or not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor

    return reviews[:total_reviews]

