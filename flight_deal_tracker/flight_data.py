import requests

class FlightData():
    "Use this as container for data from find_cheapest_flight function and store the relevant information of cheapest flight."

    def __init__(self, price, origin_airport, destination_airport, out_date, return_date):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date


def find_cheapest_flight(data, return_date):
    "Handles empty data and finds the cheapest flight. It directly forms an object for FlightData class."

    # Check if data is empty or not
    if not data:
        return None

    # Find the cheapest flight and return dicionary of that flight in cheapest variable.
    cheapest = min(data, key=lambda option: option["price"])

    # There is can be multiple segements in between as in multiple flights to reach the destination.
    segments = cheapest["flights"]

    # Checks if the list is empty.
    if not segments:
        return None

    # First segment is the initial location and last is the destination. Between flights is not needed.
    first_segment = segments[0]
    last_segment = segments[-1]

    # Flight data object is created in main.py directly.
    return FlightData(
        price=cheapest["price"],
        origin_airport=first_segment["departure_airport"]["id"],
        destination_airport=last_segment["arrival_airport"]["id"],
        out_date=first_segment["departure_airport"]["time"].split()[0],
        return_date=return_date,
    )