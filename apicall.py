import requests

def get_weather(city):
    response = requests.get(f"https://wttr.in/Rajkot?format=j1")
    return response.json()['current_condition'][0]["FeelsLikeC"]

print(get_weather("Ahmedabad"))
print(get_weather("surat"))
print(get_weather("mumbai"))