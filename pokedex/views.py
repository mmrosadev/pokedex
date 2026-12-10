from django.shortcuts import render
from .services import get_pokemons, get_pokemon_id

def load_pokemons(request):

    try:
        offset = int(request.GET.get('offset', 0))
        print(offset)
    except ValueError:
        offset = 0

    offset = max(0, offset)
    limit = 9

    context = {'pokemons': []}

    try:
        data = get_pokemons(offset=offset)
        pokemons = data['results']

        for pokemon in pokemons:
            pokemon['id'] = pokemon['url'].strip('/').split('/')[-1]


        prev_offset = max(0, offset - limit) if data.get('previous') else None
        next_offset = (offset + limit) if data.get('next') else None
        
        context = {
            'pokemons': pokemons,
            'prev_offset': prev_offset,
            'next_offset': next_offset,
        }

    except Exception:
        print('Deu ruim, parceiro!')

    return render(request, 'home.html', context)

def load_pokemon_details(request, pokemon_id: int):

    try:
        data = get_pokemon_id(pokemon_id)

        id = data['id']
        name = data['name']
        height = data['height']
        weight = data['weight']
        image = data['sprites']['other']['home']['front_default']

        context = {
            'pokemon': {
                'id': id,
                'name': name,
                'height': height,
                'weight': weight,
                'image': image,
            }
        }
        
    except Exception:
        print('Deu ruim, parceiro!')

    return render(request, 'details.html', context)