api_key = '035e7590ad5e414e6850909af504191b'

from logging import exception

import requests

try:
    user_input = input("Enter the name of the city: ").strip()
    if not user_input:
        raise valueerror("City name cannot be empty. ")

except exception as e:
    print(f"Error: {e}") 

weather_data = requests.get(f'http://api.openweathermap.org/data/2.5/weather?q={user_input}&appid={api_key}&units=metric')

if weather_data.json()['cod'] == '400':
    print("No city found")
else:    
  weather = weather_data.json()['weather'][0]['main']
  temp = round(weather_data.json()['main']['temp'])

  print(f"The weather in {user_input} is {weather} ")
  print(f"The temperature in {user_input} is: {temp}°C")

