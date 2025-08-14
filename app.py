import os
import logging
from flask import Flask, render_template, request, jsonify, flash
from weather_service import WeatherService

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

# Initialize weather service
weather_service = WeatherService()


@app.route('/', methods=['GET', 'POST'])
def index():
    """Main page with weather search form and weather data handling."""
    if request.method == 'GET':
        # Just show the search form
        return render_template('index.html')
    
    # Handle POST request (form submission)
    try:
        city = request.form.get('city', '').strip()
        if not city:
            flash('Please enter a city name.', 'error')
            return render_template('index.html')

        # Get weather data
        weather_data = weather_service.get_weather(city)

        if weather_data:
            return render_template('index.html', weather=weather_data, city=city)
        else:
            flash(f'Weather data not found for "{city}". Please check the city name and try again.', 'error')
            return render_template('index.html')

    except Exception as e:
        logging.error(f"Error getting weather data: {str(e)}")
        flash('An error occurred while fetching weather data. Please try again.', 'error')
        return render_template('index.html')


@app.route('/api/weather/<city>')
def api_weather(city):
    """API endpoint for weather data (for JavaScript calls)."""
    try:
        weather_data = weather_service.get_weather(city)
        if weather_data:
            return jsonify(weather_data)
        else:
            return jsonify({'error': 'City not found'}), 404
    except Exception as e:
        logging.error(f"API error getting weather data: {str(e)}")
        return jsonify(
            {'error': 'An error occurred while fetching weather data'}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
