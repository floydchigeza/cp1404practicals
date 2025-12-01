from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    # Modified function to return HTML with a header
    return '<h1>Hello World :)</h1>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9.0 / 5 + 32


@app.route('/convert/<celsius_value>')
def convert(celsius_value):
    try:
        celsius_float = float(celsius_value)
        fahrenheit = celsius_to_fahrenheit(celsius_float)
        return f"{celsius_float}°C = {fahrenheit:.2f}°F"
    except ValueError:
        return "Invalid temperature. Please enter a number."


if __name__ == '__main__':
    app.run()
