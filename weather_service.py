import os
import requests
import logging
from typing import Optional, Dict, Any

class WeatherService:
    """Service for fetching weather data from OpenWeatherMap API."""
    
    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY', 'your_api_key_here')
        self.base_url = 'https://api.openweathermap.org/data/2.5/weather'
        
    def get_weather(self, city: str) -> Optional[Dict[str, Any]]:
        """
        Get current weather data for a city.
        
        Args:
            city: Name of the city
            
        Returns:
            Dictionary with weather data or None if not found
        """
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'  # Get temperature in Celsius
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                # Extract relevant weather information
                weather_info = {
                    'city': data['name'],
                    'country': data['sys']['country'],
                    'temperature_c': round(data['main']['temp']),
                    'temperature_f': round((data['main']['temp'] * 9/5) + 32),
                    'feels_like_c': round(data['main']['feels_like']),
                    'feels_like_f': round((data['main']['feels_like'] * 9/5) + 32),
                    'humidity': data['main']['humidity'],
                    'pressure': data['main']['pressure'],
                    'description': data['weather'][0]['description'].title(),
                    'main': data['weather'][0]['main'],
                    'icon': data['weather'][0]['icon'],
                    'wind_speed': data.get('wind', {}).get('speed', 0),
                    'wind_deg': data.get('wind', {}).get('deg', 0),
                    'visibility': data.get('visibility', 0) / 1000 if data.get('visibility') else None  # Convert to km
                }
                
                return weather_info
                
            elif response.status_code == 404:
                logging.warning(f"City not found: {city}")
                return None
            else:
                logging.error(f"API error: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.Timeout:
            logging.error("Request timeout while fetching weather data")
            return None
        except requests.exceptions.RequestException as e:
            logging.error(f"Request error: {str(e)}")
            return None
        except Exception as e:
            logging.error(f"Unexpected error: {str(e)}")
            return None
    
    def get_weather_icon_url(self, icon_code: str) -> str:
        """Get the URL for weather icon from OpenWeatherMap."""
        return f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
