from recipes.adapters.repository import AbstractRepository
from recipes.domainmodel.recipe import Recipe


def get_number_of_recipes(repo: AbstractRepository):
    return repo.get_number_of_recipes()


def get_recipes(repo: AbstractRepository, page: int = 1, page_size: int = 10, sort_method: str = 'name'):
    return repo.get_recipes(page, page_size, sort_method)
