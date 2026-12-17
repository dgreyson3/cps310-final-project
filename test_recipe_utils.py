"""Tests for the starter Recipe & Meal Planner."""

import json, pytest

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, search_by_ingredient, suggest_random_meal, scale_recipe


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample



def test_search_by_ingredient_returns_all_matching_recipes():

    #arrange
    recipes = [
        {"name": "Chicken Alfredo", "ingredients": [{"name": "parmesan cheese"}]},
        {"name": "Veggie Omelet", "ingredients": [{"name": "eggs"}]},
        {"name": "Tomato Basil Pasta", "ingredients": [{"name": "parmesan cheese"}]},
    ]

    #act
    matches = search_by_ingredient(recipes, "parmesan")

    #assert
    expected_names = ["Chicken Alfredo", "Tomato Basil Pasta"]

    actual_names = []
    for recipe in matches:
        actual_names.append(recipe["name"])

    assert actual_names == expected_names
    
    


def test_search_by_ingredient_ignores_case():
    #arrange
    omelet = {"name": "Veggie Omelet", "ingredients": [{"name": "spinach"}]}
    recipes = [omelet]

    #act
    matches = search_by_ingredient(recipes, "SpInAcH")

    #assert
    assert matches == [omelet]


def test_search_by_ingredient_returns_no_matches_for_blank_input():
    #arrange
    recipes = [
        {"name": "Veggie Omelet", "ingredients": [{"name": "spinach"}]}
    ]

    #act
    matches = search_by_ingredient(recipes, "   ")

    #assert
    assert matches == []


def test_search_by_ingredient_returns_no_matches_for_unknown_ingredient():
    #arrange
    recipes = [
        {"name": "Veggie Omelet", "ingredients": [{"name": "spinach"}]}
    ]

    #act
    matches = search_by_ingredient(recipes, "cinnamon")

    #assert
    assert matches == []
    
def test_suggest_random_meal_returns_the_only_recipe():
    #arrange
    omelet = {"name": "Veggie Omelet"}
    recipes = [omelet]

    #act
    suggestion = suggest_random_meal(recipes)

    #assert
    assert suggestion == omelet
    
    

def test_suggest_random_meal_returns_none_for_an_empty_collection():
    #arrange
    recipes = []

    #act
    suggestion = suggest_random_meal(recipes)

    #assert
    assert suggestion is None


def test_suggest_random_meal_returns_a_recipe_from_the_collection():
    #arrange
    recipes = [
        {"name": "Veggie Omelet"},
        {"name": "Chicken Alfredo"},
        {"name": "Berry Smoothie"},
    ]

    #act
    suggestion = suggest_random_meal(recipes)

    #asserts
    assert suggestion in recipes
    
    
def test_scale_recipe_halves_quantities_and_preserves_original():
    #arrange
    recipe = {
        "name": "Chicken Alfredo",
        "servings": 4,
        "ingredients": [
            {"name": "fettuccine", "quantity": 12, "unit": "oz"},
            {"name": "chicken breast", "quantity": 1.5, "unit": "lb"},
        ],
    }

    #act
    scaled = scale_recipe(recipe, 2)

    #assert
    assert scaled["servings"] == 2
    assert scaled["ingredients"][0]["quantity"] == 6
    assert scaled["ingredients"][1]["quantity"] == 0.75

    assert recipe["servings"] == 4
    assert recipe["ingredients"][0]["quantity"] == 12
    assert recipe["ingredients"][1]["quantity"] == 1.5
    


def test_scale_recipe_doubles_quantities_when_servings_double():
    #arrange
    recipe = {
        "servings": 2,
        "ingredients": [{"name": "rice", "quantity": 1.5, "unit": "cups"}],
    }

    #act
    scaled = scale_recipe(recipe, 4)

    #assert
    assert scaled["servings"] == 4
    assert scaled["ingredients"][0]["quantity"] == 3


def test_scale_recipe_keeps_quantities_for_same_serving_count():
    #arrange
    recipe = {
        "servings": 2,
        "ingredients": [{"name": "rice", "quantity": 1.5, "unit": "cups"}],
    }

    #act
    scaled = scale_recipe(recipe, 2)

    #assert
    assert scaled == recipe


@pytest.mark.parametrize("new_servings", [0, -1])
def test_scale_recipe_rejects_nonpositive_servings(new_servings):
    #arrange
    recipe = {
        "servings": 2,
        "ingredients": [{"name": "rice", "quantity": 1.5, "unit": "cups"}],
    }

    #act/assert
    with pytest.raises(ValueError):
        scale_recipe(recipe, new_servings)