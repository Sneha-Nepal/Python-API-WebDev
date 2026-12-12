import secret as sf
from data_manager import DataManager 
import requests_cache

requests_cache.install_cache(
    
)

dm = DataManager(sf.sheety_bearer_token)
sheety_data = dm.sheety_get_data()
print(sheety_data)
