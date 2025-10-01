import os
from pathlib import Path

from recipes.adapters.repository import AbstractRepository
from recipes.adapters.datareader.csv_parser import CSVDataReader


def populate(data_path: Path, repo: AbstractRepository, database_mode: bool):
    dir_name = os.path.abspath(data_path)
    recipe_filename = os.path.join(dir_name, "recipes.csv")
    reader = CSVDataReader(recipe_filename)
    reader.read_recipes_csv()

    authors = reader.dataset_of_authors
    recipes = reader.dataset_of_recipes
    categories = reader.dataset_of_categories


    repo.add_multiple_recipes(recipes)
    repo.add_multiple_authors(authors)
    if database_mode:
        recipe_images = reader.dataset_of_recipe_images
        if recipe_images:
            repo.add_multiple_recipe_images(recipe_images)