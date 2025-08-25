from flask import Flask, jsonify
import requests
import random

app = Flask(__name__)

@app.route('/breeds-dogs', methods=['GET'])
def get_random_dog_breed():
    try:

        response = requests.get('https://dogapi.dog/api/v2/breeds', timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
 
        if 'data' not in data or not data['data']:
            return jsonify({'error': 'No dog breeds found'}), 404
        

        breeds = data['data']
        random_breed = random.choice(breeds)
        

        breed_info = {
            'breed': random_breed['attributes']['name'],
            'description': random_breed['attributes']['description']
        }
        
        return jsonify(breed_info)
        
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Failed to fetch data: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500


@app.route('/')
def home():
    return """
    <h1>Dog Breeds API</h1>
    <p>Перейдіть за посиланням: <a href="/breeds-dogs">/breeds-dogs</a></p>
    """

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)