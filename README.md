# CPS 310 Recipe & Meal Planner

A Python command-line app for finding recipes, deciding what to cook, and adjusting ingredient quantities for the number of people you plan to serve. The included collection contains 10 recipes.

## Run locally

Use Python 3.12 to match the project’s Docker setup. Clone or download the repository, then open a terminal in the folder containing `app.py` and `config.json`. The app reads its settings from `config.json`. The `recipe_file` setting points to `recipes.json`.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

## Use the planner

Enter a number at the main menu. When a search asks for a name, type your search text. When a numbered recipe list asks for a selection, enter the recipe number.

| Option | Action | Example |
| --- | --- | --- |
| 1 | List all recipes | View the 10 included recipes and their categories. |
| 2 | Search by recipe name | Enter `chicken` to find Chicken Alfredo and Chicken Caesar Wrap. |
| 3 | Filter by category | Enter `Breakfast` to see the three breakfast recipes. |
| 4 | View recipe details | Select a recipe to see servings, prep time, cook time, and ingredients. |
| 5 | Search by ingredient | Enter `parmesan` to find Chicken Alfredo and Tomato Basil Pasta. Partial names and mixed case work. |
| 6 | Suggest a random meal | Display one recipe from the collection. A later suggestion can repeat. |
| 7 | Scale a recipe by servings | Select a recipe and enter a positive whole number. The app displays adjusted quantities and keeps the original recipe intact. |
| 8 | Exit | Return to the terminal. |

To try scaling, choose **7**, select **1** for Chicken Alfredo, and enter **2** servings. The displayed fettuccine quantity changes from 12 oz to 6 oz. Choose **4** and select Chicken Alfredo again to see its original 4 servings and 12 oz.

## Run the tests

With the virtual environment active, run the suite from the project folder:

```bash
python -m pytest -v
```

The suite covers JSON loading, name search, category filtering, ingredient matching, random meal suggestions, and serving calculations. GitHub Actions runs pytest for pull requests targeting `main` and for pushes to `main`. Open the repository’s **Actions** tab to inspect a run.

## Run with Docker

Start Docker Desktop or Docker Engine. From the folder containing `Dockerfile`, build the image and start the interactive menu:

```bash
docker build -t cps310-meal-planner .
docker run --rm -it cps310-meal-planner
```

The `-it` flags let you enter menu choices. Choose **8** to exit. Docker removes the stopped container and keeps the image for the next run. Rebuild the image after changing the code or recipe data.
