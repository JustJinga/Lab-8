from flask import Blueprint, render_template, request

import recipes.adapters.repository as repo
import recipes.browse.services as services

browse_blueprint = Blueprint('recipes_bp', __name__)

@browse_blueprint.route('/browse', methods=['GET'])
def browse_recipes():
    page = int(request.args.get('page', 1))
    page_size = 10

    recipes_list = services.get_recipes(repo.repo_instance, page=page, page_size=page_size)
    total_recipes = services.get_number_of_recipes(repo.repo_instance)

    return render_template(
        'browse.html',
        title='Browse Recipes | CS235 Recipe Library',
        heading='Browse Recipes',
        recipes=recipes_list,
        total_recipes=total_recipes
    )