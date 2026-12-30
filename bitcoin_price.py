import requests

response = requests.get("https://coindesk.com")
print(response.content)