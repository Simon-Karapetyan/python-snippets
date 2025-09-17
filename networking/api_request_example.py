"""
api_request_example.py

Demonstrates how to make GET and POST requests using the requests library.
Useful for interacting with public APIs and RESTful services.
"""

import requests


def make_get_request():
    """
    Makes a GET request to a public API and prints the JSON response.
    """
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)

    print("GET Request:")
    print("Status Code:", response.status_code)
    if response.ok:
        print("Response JSON:", response.json())
    print("-" * 50)


def make_post_request():
    """
    Makes a POST request to a test API with example data.
    """
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": "Test Post",
        "body": "This is a test post created using Python.",
        "userId": 1
    }

    response = requests.post(url, json=payload)

    print("POST Request:")
    print("Status Code:", response.status_code)
    if response.ok:
        print("Response JSON:", response.json())
    print("-" * 50)


if __name__ == "__main__":
    make_get_request()
    make_post_request()
