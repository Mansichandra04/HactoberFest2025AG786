import requests

city = input("Enter city: ")
url = f"https://wttr.in/{city}?format=3"
try:
    print("☁ Weather:", requests.get(url, timeout=5).text)
except Exception as e:
    print("Error:", e)
