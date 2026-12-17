"""Utility functions for the Recipe & Meal Planner."""

import json, random


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]

def search_by_ingredient(recipes, search_term):
    """Return recipes that contain an ingredient matching the search term."""
    search_term = search_term.strip().lower()
    matches = []

    if not search_term:
        return matches

    for recipe in recipes:
        for ingredient in recipe["ingredients"]:
            ingredient_name = ingredient["name"].lower()

            if search_term in ingredient_name:
                matches.append(recipe)
                break

    return matches

def suggest_random_meal(recipes):
    """Return a random recipe, or None if the collection is empty."""
    if not recipes:
        return None

    return random.choice(recipes)