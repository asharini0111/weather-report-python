import requests
# Step 1: Read your API key from file
with open("api_key.txt", "r") as file:
    api_key = file.read().strip()

# Step 2: Get city name from user
city = input("Enter city name: ")

# Step 3: Build the API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Step 4: Make the request
response = requests.get(url)

# Step 5: Handle the response
if response.status_code == 200:
    data = response.json()  # Convert JSON → Python dictionary
    temp = data['main']['temp']
    humidity = data['main']['humidity']
    condition = data['weather'][0]['description']

    print(f"\n🌤️ Weather in {city.title()}:")
    print(f"Temperature: {temp}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")

    # Step 6: (Optional) Save results to a file
    with open("history.txt", "a") as file:
        file.write(f"{city},{temp},{humidity},{condition}\n")

else:
    print("❌ City not found or error fetching data.")