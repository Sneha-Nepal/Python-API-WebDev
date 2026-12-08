import requests
import secret as sf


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

graph_response = requests.post(url=graph_endpoint_pixela, json=graph_parameters, headers=header)
print(graph_response.text)
