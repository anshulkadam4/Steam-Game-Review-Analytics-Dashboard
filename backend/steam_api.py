import requests


def get_reviews(app_id, total_reviews=1000):

    reviews = []
    cursor = "*"

    while len(reviews) < total_reviews:
        params = {
            "json": 1,
            "language": "english",
            "num_per_page": 100,
            "cursor": cursor,
        }

        response = requests.get(
            f"https://store.steampowered.com/appreviews/{app_id}", params=params
        )

        data = response.json()

        reviews.extend(data["reviews"])

        cursor = data["cursor"]

        if len(data["reviews"]) == 0:
            break

    return reviews[:total_reviews]
