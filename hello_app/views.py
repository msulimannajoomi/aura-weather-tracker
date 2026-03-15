from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
import requests

def hello_world(request):
    return render(request, 'hello_app/hello.html')

def get_weather_data(request):
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')
    date = request.GET.get('date')  # Format: YYYY-MM-DD
    
    if not lat or not lon or not date:
        return JsonResponse({'error': 'Missing parameters'}, status=400)
    
    # Open-Meteo API URL with daily and hourly details
    # We fetch daily for summary and hourly for the 24h scroll
    url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        f"&daily=temperature_2m_max,temperature_2m_min,weathercode,precipitation_sum,precipitation_probability_max,windspeed_10m_max"
        f"&hourly=temperature_2m,weathercode,precipitation_probability"
        f"&start_date={date}&end_date={date}&timezone=auto"
    )
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Daily Summary
        weather_info = {
            'max_temp': data['daily']['temperature_2m_max'][0],
            'min_temp': data['daily']['temperature_2m_min'][0],
            'weather_code': data['daily']['weathercode'][0],
            'rain_sum': data['daily']['precipitation_sum'][0],
            'rain_prob': data['daily']['precipitation_probability_max'][0],
            'wind': data['daily']['windspeed_10m_max'][0],
            # Hourly data (24 entries)
            'hourly': []
        }
        
        for i in range(24):
            weather_info['hourly'].append({
                'time': data['hourly']['time'][i].split('T')[1], # Get HH:MM
                'temp': data['hourly']['temperature_2m'][i],
                'code': data['hourly']['weathercode'][i],
                'prob': data['hourly']['precipitation_probability'][i]
            })
            
        return JsonResponse(weather_info)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
