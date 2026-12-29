import requests

pokemon_name = input("Enter a Pokémon name: ").lower().strip()
url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    name = data["name"].capitalize()
    height = data["height"]
    weight = data["weight"]

    print(f"\n--- {name} ---")
    print(f"Height: {height} | Weight: {weight}")

    print("Abilities:")
    for item in data["abilities"]:
        ability_name = item["ability"]["name"]
        print(f" - {ability_name}")

else:
    print(f"Could not find '{pokemon_name}'. (Error code: {response.status_code})")

