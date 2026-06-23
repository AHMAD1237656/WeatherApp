# import os
# import requests
# from django.shortcuts import render
# from .forms import CityForm

# def get_weather(request):
#     api_key = os.getenv('WEATHER_API_KEY')  # Environment variable se key fetch
#     data = None

#     if request.method == 'POST':
#         form = CityForm(request.POST)
#         if form.is_valid():
#             city = form.cleaned_data['city']  # User input city
#             url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
#             response = requests.get(url)
#             data = response.json()
#     else:
#         form = CityForm()
#         # Default city agar user ne kuch enter nahi kiya
#         city = "Faisalabad"
#         url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
#         response = requests.get(url)
#         data = response.json()

#     return render(request, 'weather.html', {'form': form, 'data': data})
import os
import requests
from django.shortcuts import render
from django.contrib import messages   # Messages framework import
from .forms import CityForm

def get_weather(request):
    api_key = os.getenv('WEATHER_API_KEY')  # Environment variable se key fetch
    data = None

    if request.method == 'POST':
        form = CityForm(request.POST)
        if form.is_valid():
            city = form.cleaned_data['city']  # User input city
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

            try:
                response = requests.get(url, timeout=5)  # timeout added
                data = response.json()

                # ✅ Error handling
                if data.get('cod') == 200:
                    messages.success(request, f"Weather data for {city} fetched successfully!")
                else:
                    messages.error(request, f"City '{city}' not found. Please try again.")
                    data = None
            except requests.exceptions.RequestException:
                messages.error(request, "Network error. Unable to fetch weather data.")
                data = None
    else:
        form = CityForm()
        # Optional: Default city weather (Faisalabad)
        city = "Faisalabad"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            response = requests.get(url, timeout=5)
            data = response.json()
        except requests.exceptions.RequestException:
            data = None
            messages.error(request, "Unable to fetch default city weather.")

    return render(request, 'weather.html', {'form': form, 'data': data})
