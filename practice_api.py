# api and json practice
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

    print("Types:")
    for item in data["types"]:
        type_name = item["type"]["name"]
        print(f" - {type_name}")
    
    print("Abilities:")
    for item in data["abilities"]:
        ability_name = item["ability"]["name"]
        print(f" - {ability_name}")

    print("Stats:")
    for item in data["stats"]:
        stat_name = item["stat"]["name"]
        stat_num = item["base_stat"]
        print(f" - {stat_name}: {stat_num}")

else:
    print(f"Could not find '{pokemon_name}'. (Error code: {response.status_code})")

