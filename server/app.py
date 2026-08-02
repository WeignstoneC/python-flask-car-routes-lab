from flask import Flask

app = Flask(__name__)

# Catalog of car models available in the fleet.
existing_models = ['Beedle', 'Crossroads', 'M2', 'Panique']


@app.route('/')
def home():
    """Return the landing page message for the car company."""
    return 'Welcome to Flatiron Cars'


@app.route('/<model>')
def model_info(model):
    """Return a fleet message based on whether the requested model exists."""
    if model in existing_models:
        return f'Flatiron {model} is in our fleet!'

    return f'No models called {model} exists in our catalog'


if __name__ == '__main__':
    app.run(debug=True)
