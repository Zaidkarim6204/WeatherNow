# Weather App

## Overview

This is a Flask-based web application that provides live weather information for cities around the world. The app integrates with the OpenWeatherMap API to fetch current weather data and presents it through a clean, responsive web interface. Users can search for any city and get comprehensive weather details including temperature, humidity, pressure, wind conditions, and weather descriptions. The application features both Celsius and Fahrenheit temperature units with easy switching functionality.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The application uses a traditional server-side rendered approach with Flask templates and Bootstrap for styling. The frontend consists of:

- **HTML Templates**: Single template (`index.html`) that serves both the search form and weather results
- **CSS Framework**: Bootstrap with a dark theme and Font Awesome icons for visual enhancement
- **JavaScript Enhancement**: Client-side functionality for temperature unit conversion and loading states
- **Responsive Design**: Mobile-first approach using Bootstrap's grid system

### Backend Architecture
The backend follows a simple MVC pattern with clear separation of concerns:

- **Flask Application (`app.py`)**: Main application with route handlers for web requests and API endpoints
- **Weather Service (`weather_service.py`)**: Dedicated service class for handling external API communication with OpenWeatherMap
- **Entry Point (`main.py`)**: Application bootstrap and configuration

The architecture prioritizes simplicity and maintainability, with error handling and logging built into each layer.

### Data Processing
Weather data is processed and normalized from the OpenWeatherMap API response:
- Temperature conversion between Celsius and Fahrenheit
- Unit standardization (visibility converted to kilometers)
- Data extraction and formatting for display purposes

### Error Handling Strategy
The application implements comprehensive error handling:
- API communication failures are gracefully handled
- User input validation with appropriate feedback
- Logging system for debugging and monitoring
- Flash messages for user notification

## External Dependencies

### Third-Party APIs
- **OpenWeatherMap API**: Primary weather data source requiring API key authentication
  - Provides current weather conditions, temperature, humidity, pressure, wind data
  - Returns weather descriptions and icon codes for visual representation

### Frontend Libraries
- **Bootstrap**: CSS framework for responsive design and UI components
- **Font Awesome**: Icon library for visual elements and user interface enhancement

### Python Libraries
- **Flask**: Web framework for request handling and template rendering
- **Requests**: HTTP client library for API communication with external services

### Environment Configuration
- **API Key Management**: OpenWeatherMap API key stored as environment variable
- **Session Secret**: Flask session security key configurable via environment
- **Development Configuration**: Debug mode and host configuration for development environment