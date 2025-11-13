import requests
from flask import Flask, render_template, request

app = Flask(__name__)


EDAMAM_APP_ID = 'your-app-id' 
EDAMAM_APP_KEY = 'your-app-key'

EDAMAM_URL = 'https://api.edamam.com/api/recipes/v2'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    
    
    if not query:
        return render_template('index.html', error="Por favor ingresa un término de búsqueda.")
    
    params = {
        'q': query,
        'app_id': EDAMAM_APP_ID,
        'app_key': EDAMAM_APP_KEY,
        'type': 'public'
    }

    try:
        response = requests.get(EDAMAM_URL, params=params)
        response.raise_for_status() 
    except requests.exceptions.RequestException as e:
     
        return render_template('index.html', error=f"Hubo un error al realizar la solicitud: {e}")
    
    if response.status_code == 200:
        data = response.json()
     
        if 'hits' in data:
            recipes = data['hits']
            return render_template('index.html', recipes=recipes)
        else:
            return render_template('index.html', error="No se encontraron recetas para tu búsqueda.")
    else:
        return render_template('index.html', error="Hubo un error al obtener las recetas.")

if __name__ == '__main__':
    app.run(debug=True)
