# Movie Recommender API

This is a simple Flask API that provides movie recommendations based on user ratings.

## Setup

1.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the application:**

    ```bash
    python app.py
    ```

## API Endpoint

*   **GET /recommend**

    **Query Parameters:**

    *   `user_id` (int): The ID of the user to get recommendations for.
    *   `n` (int, optional): The number of recommendations to return (default: 3).

    **Example:**

    ```
    http://localhost:5000/recommend?user_id=1&n=5
    ```
