import requests
from bs4 import BeautifulSoup
import json
from tabulate import tabulate

def get_weather(city):
    """
    Scrapes weather info for a given city using wttr.in
    """
    # wttr.in provides simple weather info in plain text or html
    url = f"https://wttr.in/{city}?format=j1" #?format=j1 को अर्थ के हो??format=j1 ले बताउँछ कि wttr.in ले JSON format मा डेटा फर्काउँछ।(JSON भनेको structured data हो — जसलाई Python मा सजिलै parse गर्न सकिन्छ।)
    
    response = requests.get(url)
    if response.status_code != 200:
        print("Failed to fetch weather data.")
        return None
    data = response.json()
    
    # Extract key weather details
    current = data['current_condition'][0]
    area = data['nearest_area'][0]['areaName'][0]['value']
    country = data['nearest_area'][0]['country'][0]['value']
    temp_c = current['temp_C']
    feels_like = current['FeelsLikeC']
    humdity = current['humidity']
    desc = current['weatherDesc'][0]['value']
    
    
    # Return dictionary
    return {
        "city":city,
        "country":country,
        "Temperature (°C)":temp_c,
        "Feels Like (°C)":feels_like,
        "Humidity (%)": humdity,
        "condition":desc,
    }
    
if __name__ == "__main__":
    print("Welcome to the weather scraper \n")
    city = input("Enter a City Name:").strip()
    
    weather = get_weather(city)
    if not weather:
        print("Could not retrieve weather data.")
    else:
        # Display  as table
        print("\n Current Weather:\n")
        print(tabulate([weather],headers="keys",tablefmt="grid"))
        
        #  Save a Json
        
        with open ("weather.json","w",encoding="utf-8") as f:
            json.dump(weather,f, indent=4, ensure_ascii=False)
        
        print("\n Weather data saved to weather.json")
        
        
        
        
    
        
        
    