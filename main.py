from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "rDDTqj1vasHWKzlq7NuvmXX45nLgRl0c2Q7yOmcO"


@app.route('/')
def index():
    return render_template(
        'index.html',
        data=None,
        error=None
    )


@app.route('/getNutrition', methods=['POST'])
def nutrition():
    food = request.form.get('food')

    if not food:
        return render_template(
            'index.html',
            data=None,
            error="Please enter a food item."
        )

    try:
        url = f"https://api.api-ninjas.com/v1/nutrition?query={food}"

        response = requests.get(
            url,
            headers={"X-Api-Key": API_KEY}
        )

        response.raise_for_status()

        nutrition_data = response.json()

        if not nutrition_data:
            return render_template(
                'index.html',
                data=None,
                error="Food not found."
            )

        data = {
            "food": food,
            "serving_size": nutrition_data[0]["serving_size_g"],
            "fat_amount": nutrition_data[0]["fat_total_g"],
            "sugar_amount": nutrition_data[0]["sugar_g"],
            "sodium_mg":nutrition_data[0]["sodium_mg"]
        }

        return render_template(
            'index.html',
            data=data,
            error=None
        )

    except requests.exceptions.RequestException:
        return render_template(
            'index.html',
            data=None,
            error="Unable to connect to the nutrition service."
        )

    except (KeyError, IndexError):
        return render_template(
            'index.html',
            data=None,
            error="Unexpected response from the API."
        )


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=8080,
        debug=True
    )