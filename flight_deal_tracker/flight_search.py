import requests

SERP_GET_ENDPOINT = "https://serpapi.com/search.json"

class FlightSearch():
    "Searches flights using SerpAPI"

    def __init__(self, api_key):
        self.api_key = api_key
        # self.header = {"X-API-KEY": api_key}

    def check_flights_get_data(self, initial_city_code, destination_city_code, from_time, to_time):
        "GET flights data through API"
        
        parametes = {
            "engine": "google_flights",
            "departure_id": initial_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time,
            "return_date": to_time,
            "type": "1",
            "adults": "1",
            "currency": "GBP",
            "api_key" : self.api_key
            }

        response = requests.get(url=SERP_GET_ENDPOINT, params=parametes)
        print(f"SERP GET cache response: {response.from_cache}")
        return response.json()
    