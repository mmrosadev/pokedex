import requests

def get_pokemons(offset=1):
    url = f"https://pokeapi.co/api/v2/pokemon/?offset={offset}&limit=9"
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()

def get_pokemon_id(pokemon_id: int):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}/"
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()