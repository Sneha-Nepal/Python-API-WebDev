import secret as sf
import requests_cache
from datetime import datetime, timedelta
from data_manager import DataManager 
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager

# Using request_cache to store the previous API response in cache instead of calling the same request again.
requests_cache.install_cache(cache_name='flight_cache', backend="sqlite", expire_after=3600)

today = datetime.now()
tomorrow = (today + timedelta(days=1)).strftime("%Y-%m-%d")
six_months_from_today = (today + timedelta(days=150)).strftime("%Y-%m-%d")

# Use POSTMAN to see the data and test requests
dm = DataManager(sf.sheety_bearer_token)
sheety_data = dm.sheety_get_data()

city_code_id_lst = sheety_data['prices']
# First city as origin_city
origin_city = city_code_id_lst[0]['iataCode']

# Use POSTMAN to see the data and test requests
fs = FlightSearch(api_key=sf.SerpAPI_KEY)
nm = NotificationManager(sid=sf.ACC_SID, auth=sf.API_KEY_TWILIO)

# Slicing the list to get all other cities except for the first one.
for destination in city_code_id_lst[1:]:
    flight_data = fs.check_flights_get_data(
        initial_city_code=origin_city, 
        destination_city_code=destination['iataCode'], 
        from_time=tomorrow, 
        to_time=six_months_from_today)

    all_flights_data = flight_data['best_flights'] + flight_data['other_flights']

    # cheapest_flight is an object of FlightData class which is directly formed through 'find_cheapest_flight' funtion.
    cheapest_flight = find_cheapest_flight(all_flights_data, return_date=six_months_from_today)

    if cheapest_flight.price != 'N/A':
        dm.update_lowest_price(cheapest_price=cheapest_flight.price, row_id=destination['id'])
        city_detail_message = f"Destination:{destination['city']} of row ID:{destination['id']} has cheapest price:{cheapest_flight.price}\n"
        print(city_detail_message)
        nm.notification_sender(message_to_send=city_detail_message)
    else:
        no_flight_msg = f"No flights found for {destination['city']}.\n"
        print(no_flight_msg)
        nm.notification_sender(message_to_send=no_flight_msg, to_num=sf.sending_number, from_num=sf.from_number)
    