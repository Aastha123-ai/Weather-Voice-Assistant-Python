import requests
import pyttsx3

engine=pyttsx3.init()
engine.setProperty("rate",170)

Api_key="7d67f0be9a1e4aee1c6b6451652d3f79"
Url="https://api.openweathermap.org/data/2.5/weather"
city=input("Enter city name : ")
params={
    "q": city,
    "appid": Api_key,
    "units": "metric"#(in degree celius or fahrenheit)
}

response=requests.get(Url,params=params)
if response.status_code==200:
    data = response.json()
    temperature=data["main"]["temp"]
    humidity=data["main"]["humidity"]
    weather=data["weather"][0]["description"] 

    print("\nWeather information : ")
    print("City",city)
    print("Temperature",temperature,"°C")
    print("Humidity",humidity,"%")
    print("Weather condition",weather.capitalize())

    if temperature > 30:
        reaction = ("kaafi garam mahoul h aj!!!")
    elif temperature < 15:
       reaction = ("Bhai Bhai Bhai bahar bhut thand h garam kapde pehno!")
    else:
        reaction = ("haash! Kitna mast mausam h aj!!")
    speech = (
        f"The city name is {city}"
        f"The Temperature of {city} is {temperature} degree celsius"
        f"{reaction}"
        f"The humidity is {humidity} percent"
        f"The weather condition is{weather}"
    )
    engine.say(speech)
    engine.runAndWait()
else:
    print("Could not find the city name.Please enter a valid city name")    




