import requests
from django.shortcuts import render

def index(request):
    weather_data = {}

    if request.method == "POST":
        city = request.POST.get("city")
        api_key = os.environ.get('WEATHER_API_KEY')
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params)
        data = response.json()

        if response.status_code == 200:
            weather_data = {
                "country_code": data["sys"]["country"],
                "coordinate": f"{data['coord']['lon']}, {data['coord']['lat']}",
                "temp": f"{data['main']['temp']} °C",
                "pressure": f"{data['main']['pressure']} hPa",
                "humidity": f"{data['main']['humidity']}%",
            }
        else:
            weather_data["error"] = data.get("message", "Error fetching data")

    return render(request, "main/index.html", weather_data)
