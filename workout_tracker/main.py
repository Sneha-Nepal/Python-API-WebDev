import requests
import secret as sf
from datetime import datetime as dt

NUTRITION_ENDPOINT = "https://app.100daysofpython.dev"
nutrition_header = {
    "x-app-id" : sf.API_ID,
    "x-app-key" : sf.API_KEY,
}
NUTRITION_POST_ENDPOINT = f"{NUTRITION_ENDPOINT}/v1/nutrition/natural/exercise"
SHEETY_GET_ENDPOINT = "https://api.sheety.co/8972b9622c112f26bc6ad95c3f308da2/workoutTracking/workouts"
SHEETY_POST_ENDPOINT = "https://api.sheety.co/8972b9622c112f26bc6ad95c3f308da2/workoutTracking/workouts"

user_input = input("What activity did you do today?\nAns: ")

today_date = dt.now().strftime("%d/%m/%Y")
today_time = dt.now().strftime("%X")

nutrition_post_data = {
    "query" : user_input,
}

nutrition_post_response = requests.post(url=NUTRITION_POST_ENDPOINT, json=nutrition_post_data, headers=nutrition_header)
print(nutrition_post_response.text)
nutrition_data = nutrition_post_response.json() 
print("Worked till getting post response by Nutrition app")

name = nutrition_data["exercises"][0]["name"].title()
calories = nutrition_data["exercises"][0]["nf_calories"]
duration = nutrition_data["exercises"][0]["duration_min"]

sheety_post_data = {
    "workout" : {
        "date" : today_date,
        "time" : today_time,
        "exercise" : name,
        "duration" : duration,
        "calories" : calories,
    }
}

sheety_header = {
    "Authorization": sf.bearer_token,
}

sheety_post_response = requests.post(url=SHEETY_POST_ENDPOINT, json=sheety_post_data, headers=sheety_header)
sheety_post_response.raise_for_status()

sheety_get_response = requests.get(url=SHEETY_GET_ENDPOINT, headers=sheety_header)
print(sheety_get_response.status_code)

print(sheety_post_response.json())
print(sheety_get_response.json())
