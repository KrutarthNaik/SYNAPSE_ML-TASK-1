from itertools import combinations

def find_strongest_pokemon_squad(pokedex, k):
   
    pokemon_names = list(pokedex.keys())
    
   
    all_squads = list(combinations(pokemon_names, k))
    
    best_squads = []
    max_unique_types = 0
    all_squads_info = []
    
    for squad in all_squads:
       
        all_types = set()
        squad_pokemon_types = {}
        
        for pokemon in squad:
            pokemon_types = pokedex[pokemon]
            
            if isinstance(pokemon_types, str):
                pokemon_types = (pokemon_types,)
            
            squad_pokemon_types[pokemon] = pokemon_types
            all_types.update(pokemon_types)
        
        unique_type_count = len(all_types)
        
        squad_info = {
            'squad': squad,
            'pokemon_types': squad_pokemon_types,
            'unique_types': sorted(list(all_types)),
            'type_count': unique_type_count
        }
        all_squads_info.append(squad_info)
        
        
        if unique_type_count > max_unique_types:
            max_unique_types = unique_type_count
            best_squads = [squad_info]
        elif unique_type_count == max_unique_types:
            best_squads.append(squad_info)
    
    return best_squads, max_unique_types, all_squads_info

def display_results(pokedex, k):
  
    print(f"🔥 POKEMON SQUAD BUILDER 🔥")
    print(f"Finding the strongest team of {k} Pokemon!\n")
    
    print("Available Pokemon:")
    for pokemon, types in pokedex.items():
        if isinstance(types, str):
            types = (types,)
        print(f"  {pokemon}: {', '.join(types)}")
    
    print(f"\n" + "="*50)
    
    best_squads, max_types, all_squads = find_strongest_pokemon_squad(pokedex, k)
    
    print(f"\nAnalyzing all possible teams of {k} Pokemon...")
    print(f"Total possible combinations: {len(all_squads)}")
    
   
    all_squads.sort(key=lambda x: x['type_count'], reverse=True)
    
    print(f"\nTop 5 squads by type diversity:")
    for i, squad_info in enumerate(all_squads[:5]):
        squad = squad_info['squad']
        types = squad_info['unique_types']
        type_count = squad_info['type_count']
        
        print(f"\n{i+1}. Squad: {', '.join(squad)}")
        print(f"   Types ({type_count}): {', '.join(types)}")
        
        
        for pokemon in squad:
            pokemon_types = squad_info['pokemon_types'][pokemon]
            print(f"   - {pokemon}: {', '.join(pokemon_types)}")
    
    print(f"\n" + "="*50)
    print(f"🏆 STRONGEST SQUAD(S) - {max_types} UNIQUE TYPES 🏆")
    
    for i, best_squad in enumerate(best_squads):
        print(f"\nOption {i+1}:")
        print(f"Squad: {', '.join(best_squad['squad'])}")
        print(f"Unique Types ({max_types}): {', '.join(best_squad['unique_types'])}")
        
        print("Individual Pokemon:")
        for pokemon in best_squad['squad']:
            pokemon_types = best_squad['pokemon_types'][pokemon]
            print(f"  - {pokemon}: {', '.join(pokemon_types)}")
    
    return best_squads, max_types


pokedex = {
    'Pikachu': ('Electric',),
    'Charizard': ('Fire', 'Flying'),
    'Lapras': ('Water', 'Ice'),
    'Machamp': ('Fighting',),
    'Mewtwo': ('Psychic', 'Fighting'),
    'Hoopa': ('Psychic', 'Ghost', 'Dark'),
    'Lugia': ('Psychic', 'Flying', 'Water'),
    'Squirtle': ('Water',),
    'Gengar': ('Ghost', 'Poison'),
    'Onix': ('Rock', 'Ground')
}


k = 6  
if __name__ == "__main__":
    best_squads, max_types = display_results(pokedex, k)
    
    print(f"\n" + "="*50)
    print("🎯 BATTLE STRATEGY ANALYSIS")
    
    if len(best_squads) == 1:
        print(f"You have found THE optimal squad with {max_types} types!")
    else:
        print(f"You have {len(best_squads)} equally strong squads, each with {max_types} types!")
        print("Choose based on your battle strategy preferences!")
    
    
    all_possible_types = set()
    for pokemon, types in pokedex.items():
        if isinstance(types, str):
            types = (types,)
        all_possible_types.update(types)
    
    coverage_percentage = (max_types / len(all_possible_types)) * 100
    print(f"\nType Coverage: {max_types}/{len(all_possible_types)} types ({coverage_percentage:.1f}%)")
    print(f"Missing types: {', '.join(sorted(all_possible_types - set(best_squads[0]['unique_types'])))}")