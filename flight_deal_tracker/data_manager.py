import requests

SHEETY_GET_ENDPOINT = "https://api.sheety.co/8972b9622c112f26bc6ad95c3f308da2/flightDealTracker/prices"
SHEETY_POST_ENDPOINT = "https://api.sheety.co/8972b9622c112f26bc6ad95c3f308da2/flightDealTracker/prices"
SHEETY_PUT_ENDPOINT = f"https://api.sheety.co/8972b9622c112f26bc6ad95c3f308da2/flightDealTracker/prices"

class DataManager():
    "Data Manager class to manage all the data that we get and send through API calls."

    def __init__(self, token):
        self.bearer_token = token
        self.header = {
                    "Authorization" : self.bearer_token,
                }

    def sheety_get_data(self):
        "Get all the data from the spreadsheet and convert to JSON data"
        
        response = requests.get(url=SHEETY_GET_ENDPOINT, headers=self.header)
        response.raise_for_status()
        data = response.json()

        print(f"Sheety GET cache response: {response.from_cache}")
        return data


    def update_lowest_price(self, cheapest_price, row_id):
        "Updates the price of the particular row or city"

        parameters = {
            "price": {"lowestPrice": cheapest_price}
        }
        response = requests.put(url=f"{SHEETY_PUT_ENDPOINT}/{row_id}", json=parameters, headers=self.header)
        data = response.json()
        print(f"Sheety PUT response done.")
        response.raise_for_status()
        return data
    