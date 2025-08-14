// Weather App JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('weatherForm');
    const searchBtn = document.getElementById('searchBtn');
    const searchSpinner = document.getElementById('searchSpinner');
    const unitToggle = document.getElementById('unitToggle');
    
    let currentUnit = 'C'; // Default to Celsius
    
    // Form submission handling
    form.addEventListener('submit', function(e) {
        showLoading(true);
    });
    
    // Unit toggle functionality
    if (unitToggle && window.weatherData) {
        unitToggle.addEventListener('click', function() {
            toggleTemperatureUnit();
        });
    }
    
    function showLoading(show) {
        if (show) {
            searchBtn.disabled = true;
            searchSpinner.classList.remove('d-none');
            document.body.classList.add('loading');
        } else {
            searchBtn.disabled = false;
            searchSpinner.classList.add('d-none');
            document.body.classList.remove('loading');
        }
    }
    
    function toggleTemperatureUnit() {
        if (!window.weatherData) return;
        
        const mainTemp = document.getElementById('mainTemp');
        const tempUnit = document.getElementById('tempUnit');
        const toggleUnit = document.getElementById('toggleUnit');
        const feelsLike = document.getElementById('feelsLike');
        const feelsUnit = document.getElementById('feelsUnit');
        
        if (currentUnit === 'C') {
            // Switch to Fahrenheit
            mainTemp.textContent = window.weatherData.temperature_f;
            feelsLike.textContent = window.weatherData.feels_like_f;
            tempUnit.textContent = 'F';
            feelsUnit.textContent = 'F';
            toggleUnit.textContent = 'C';
            currentUnit = 'F';
        } else {
            // Switch to Celsius
            mainTemp.textContent = window.weatherData.temperature_c;
            feelsLike.textContent = window.weatherData.feels_like_c;
            tempUnit.textContent = 'C';
            feelsUnit.textContent = 'C';
            toggleUnit.textContent = 'F';
            currentUnit = 'C';
        }
    }
    
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Form validation
    const cityInput = document.getElementById('city');
    cityInput.addEventListener('input', function() {
        const value = this.value.trim();
        if (value.length > 0) {
            this.classList.remove('is-invalid');
        }
    });
    
    // Focus on city input when page loads
    if (cityInput && !cityInput.value) {
        cityInput.focus();
    }
});
