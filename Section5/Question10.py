import requests

url = "https://jsonplaceholder.typicode.com/users"

data = requests.get(url)

if data.status_code == 200:
    for i in data.json():
        print(f"{i["name"]} : {i['email']} : {i["phone"]}\n")
else:
    print("Error with Status code : ",data.status_code)