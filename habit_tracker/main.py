import requests
import secret as sf
from datetime import datetime as dt


user_endpoint_pixela = "https://pixe.la/v1/users"
user_parameters = {
    "token" : sf.token,
    "username" : sf.username,
    "agreeTermsOfService" :"yes",
    "notMinor" : "yes"

}

"""
User to be created before using 'Pixela' api. Done using below texts.

user_response = requests.post(url=user_endpoint_pixela, json=user_parameters)
print(user_response.text)

"""

graph_endpoint_pixela = f"{user_endpoint_pixela}/{sf.username}/graphs"
graph_parameters = {
    "id" : "graph1",
    "name" : "Testing Graph",
    "unit" : "commit",
    "type" : "int",
    "color" : "ajisai"
}

header = {
    "X-USER-TOKEN" : sf.token
}

"""
Graph created using 'Pixela' api. Done using below texts.

graph_response = requests.post(url=graph_endpoint_pixela, json=graph_parameters, headers=header)
print(graph_response.text)
"""


# Creating a commit
today = dt.now()
formatted_date = today.strftime("%Y%m%d")

creation_endpoint_pixela = f"https://pixe.la/v1/users/{sf.username}/graphs/graph1"
creation_data = {
    "quantity" : "5",
}

# creation_response = requests.post(url=creation_endpoint_pixela, json=creation_data, headers=header)
# print(creation_response.text)


# Updating a commit
# creation_put_response = requests.put(url=f"{creation_endpoint_pixela}/20261208", json=creation_data, headers=header)
# print(creation_put_response.text)

# Deleting a commit. This deletes the whole data
delete_response = requests.delete(url=f"{user_endpoint_pixela}/{sf.username}", headers=header)
print(delete_response.text)
