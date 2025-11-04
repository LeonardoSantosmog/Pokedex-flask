import os 
from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def home():
    url = "https://pokeapi.co/api/v2/pokemon?limit=100" 

    response = requests.get(url)
    pokemons = response.json()['results']

    for pokemon in pokemons:
        poke_data = requests.get(pokemon['url']).json()
        pokemon['image'] = poke_data ['sprites']['front_default']
    
    return render_template('index.html', pokemons=pokemons)

if __name__ == '__main__':
    app.run(debug=True)
