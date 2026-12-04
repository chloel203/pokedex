import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
moves=open("./moves.json", encoding="utf8")
move=json.load(moves)
def wholepokedex(data, moves):
    lang=input("what language? english, japanese, chinese, french? : ")
    def pokedex(data):
        for item in data:
            print(item["name"][lang])
    pokedex(data)
    def type(data):
        pokemon_type=input("what pokemon type do you want to view: ")
        pokemonfound=[]
        for item in data:
            if pokemon_type in item["type"]:
                pokemonfound.append(item["name"][lang])
        print(pokemonfound)
    type(data)
    def name(data):
        x=input("which pokemon would you like to view: ")
        pokemon_search=[
            pokemon for pokemon in data
            if 'name' in pokemon
            and lang in pokemon['name']
            and x.lower() in pokemon['name'][lang].lower()
        ]
        for pokemon in pokemon_search:
            print(pokemon['name'][lang])
    name(data)
    def moves(move):
        y=input("which pokemon moves would u like to view")
        for pokemon in data:
            if y.lower() in pokemon["name"][lang].lower():
                types=pokemon["type"]
        for x in move:
            if x["type"] in types:
                print(x["ename"]) 
    moves(move)
wholepokedex(data, moves)
   

