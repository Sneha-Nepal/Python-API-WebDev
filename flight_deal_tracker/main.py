import secret as sf
import requests_cache
from datetime import datetime, timedelta
from data_manager import DataManager 
from flight_search import FlightSearch
from flight_data import find_cheapest_flight

# Using request_cache to store the previous API response in cache instead of calling the same request again.
requests_cache.install_cache(cache_name='flight_cache', backend="sqlite", expire_after=3600)

today = datetime.now()
tomorrow = (today + timedelta(days=1)).strftime("%Y-%m-%d")
six_months_from_today = (today + timedelta(days=150)).strftime("%Y-%m-%d")

# Use POSTMAN to see the data and test requests
dm = DataManager(sf.sheety_bearer_token)
sheety_data = dm.sheety_get_data()

cities_code = {item['city']: item['iataCode'] for item in sheety_data['prices']}

# Use POSTMAN to see the data and test requests
fs = FlightSearch(api_key=sf.SerpAPI_KEY)
flight_data = fs.check_flights_get_data(initial_city_code=cities_code['Paris'], destination_city_code=cities_code['Tokyo'], from_time=tomorrow, to_time=six_months_from_today)
all_flights_data = flight_data['best_flights'] + flight_data['other_flights']

# cheapest_flight is an object of FlightData class which is directly formed through 'find_cheapest_flight' funtion.
cheapest_flight = find_cheapest_flight(all_flights_data, return_date=six_months_from_today)

if cheapest_flight is None:
    pass
else:
    pass
