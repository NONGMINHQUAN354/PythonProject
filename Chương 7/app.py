from flask import Flask, jsonify, request
from http import HTTPStatus

app = Flask(__name__)

recipes = [
    {
        'id': 1,
        'name': 'Sang Tien Xu',
        'description': 'Ham an luoi lam'
    },
    {
        'id': 2,
        'name': 'Long Ma Bac Ninh',
        'description': 'Da 2 Chan Nhu 1 Quay Nhu Quat Tran'
    }
]
@app.route('/recipes', methods=['GET'])
def get_recipes():
    return jsonify({'recipes': recipes})

@app.route('/recipes/<int:id>', methods=['GET'])
def get_recipe(id):
    recipe = next((recipe for recipe in recipes if recipe['id'] == id), None)
    if recipe is None:
        return jsonify(recipe)
    return jsonify({'message': 'recipe not found'}), HTTPStatus.NOT_FOUND

@app.route('/recipes', methods=['POST'])
def create_recipe():
    data = request.get_json()

    name = data.get('name')
    description = data.get('description')

    recipe = {
        'id': len(recipes) + 1,
        'name': name,
        'description': description
    }

    recipes.append(recipe)
    return jsonify(recipe), HTTPStatus.CREATED

@app.route('/recipes/<int:id>', methods=['PUT'])
def update_recipe(recipe_id):
    recipe = next((recipe for recipe in recipes if recipe['id'] == recipe_id), None)

    if not recipe:
        return jsonify({'message': 'recipe not found'}), HTTPStatus.NOT_FOUND

    data = request.get_json()

    recipe.update(
        {
            'name': data.get('name'),
            'description': data.get('description')
        }
    )
    return jsonify(recipe)

@app.route('/recipes/<int:id>', methods=['DELETE'])
def delete_recipe(id):
    recipe = next((recipe for recipe in recipes if recipe['id'] == id), None)
    if not recipe:
        return jsonify({'message': 'recipe not found'}), HTTPStatus.NOT_FOUND
    recipes.remove(recipe)
    return '', HTTPStatus.NO_CONTENT
if __name__ == '__main__':
    app.run(debug=True)