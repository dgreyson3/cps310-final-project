# CPS 310 Final Project — Final Reflection

## 1. Project Summary

Which three features did you choose?

What does each feature do in your final project?

**Response:**
Recipe management - Search by ingredient

- Lets a user enter all or pat of an incredient name and find recipes. WHen entering parmesan, the planner will giv eback chicek alfredo and tomato basil pasta

Meal Planning - Random Meal Selection

- Picks a recipe at random and displays its details

Grocery - Scale recipe by servings

- Lets the user choose a recup tand scale its serving size. For exmaple, you can scale the servings from 4 to 2 which cuts it in half.

---

## 2. Feature Challenge

Which feature was the most difficult to implement?

What specifically made it challenging?

**Response:**
The hardest feature to add was the scale recipes by servings. The difficulty came from using the recuper picker for two differnet menuy options. We needed to display the recipe for option 4, and we needed to scale the recipe for option 7. I inintally had choose_recipe() just printing the recipe. I had to adjust to make choose_recipe() reutrn the recipe itself, and making option 4 prrint that recipe. This allowed option 7 to take hte reciep and scale it.

---

## 3. Git Workflow

Identify one branch and one pull request that best represent your development process.

What work happened there, and why did you separate that work from `main`?

**Response:**

The branch that represents my dev process the best is my scape-recipe-servings branch. The pull request fits for that as well that I have linked below:

https://github.com/dgreyson3/cps310-final-project/pull/8

This branch added the serving size scaling, scale_recipe in recipe utils, and connected it to option 7 in the app.

My workflow for each branch always worked like this:

1. Start a new branch
2. Create an initial test for the function
3. Run the tests to make sure it fails
4. Implement the function
5. Run to see if it passes intial check
6. add edge case tests to the function
7. Run tests to ensure function is working
8. Wire it into app.py
9. Build and run with docker and test functionatily to fix any issues before making a pull

This branching system let me test my changes without messing up the main branch. This pull brought calculations, menu changes, and tests as one for the merge.

---

## 4. Commit Quality

Identify one commit from your history that you think is especially good.

What makes it a useful commit?

**Response:**
6900d72 Scale ingredient quantities by servings while preserving the original recipe

This commit adds scale_recipe() and a test that scales a recipe from four severings to two.

You can see how the calculation works, why the function copies the ingredients, and what would break if it changed the original recipe.

Not puttin the menu changes in this commmit is a choice as well. This makes it so bug testing it is a bit easier because less happened on this commit.

---

## 5. Testing Confidence

Which test gives you the most confidence in your project?

Why?

**Response:**
The ingredient-search test in test_recipe_utils.py gives me the most confidence.

I like this test because it checks which recipes come back. An empty result, a missing match, or an unrelated recipe would each cause the test to fail. It also checks something specific to this feature. Pdarmesan appears in the ingredient lists but none of the recipes contain that in the name.

---

## 6. Testing Curveball

Your entire test suite passes, but a user reports that one of your features is broken.

How could both things be true?

**Response:**

My tests could all pass while a user still encounters a bug because the tests and the user can reach the same feature through different paths. My scaling test calls scale_recipe() with a recipe and a serving count. A user starts at menu option 7 and selects a recipe first.

To catch those sort of bugs, I could add testing to go through the same menu a user would to ensure it is wokring cleanly.

---

## 7. Regression

Describe one bug, mistake, or unintended behavior that your tests caught during development.

What test exposed it?

**Response:**

I was doing a menu test that exposed a bug in my serving-size function. I chose option 7 and selected Chicken Alfredo. I expected the planner to ask for a new serving count, but it displayed the recipe and returned to the main menu. This was a problem with choose_recipe() simply displaying the recipe.

I had to change choose_recipe() to return the selected recipe itself, which resolved the bug.

---

## 8. Docker

What problem does your Docker setup solve that `requirements.txt` alone does not?

**Response:**

My requirements.txt has the version of pytest, but another developer running the project locally still needs to install Python and start the app. My Dockerfile uses Python, sets /app as the working directory, copies the code and JSON files there, and starts the planner.

Once the image is built, someone with Docker can run docker run --rm -it cps310-meal-planner without setting up a local Python environment.

## 9. Docker Curveball

Your project works correctly on your computer but fails inside Docker.

What are two things you would investigate first, and why?

**Response:**

1. I would check that the Dockerfile copies config.json and recipes.json into /app and starts the app there. The planner needs both files to load the recipes.

2. If the menu opened but I couldn't type a choice, I would run docker run --rm -it cps310-meal-planner. The -it flags let me interact with the menu.

---

## 10. Continuous Integration

Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.

**Response:**

When I open or update a pull request into main GitHub Actions runs the workflow in tests.yml. It starts a fresh Ubuntu runner, sets up Python 3.12, and installs the dependencies from requirements.txt. Then it runs python -m pytest -v.

---

## 11. CI Curveball

What does a green CI result prove about your project?

What does it **not** prove?

**Response:**

A green CI result means GitHub installed my project's dependencies and all my automated tests passed for that commit.

It does not prove every menu option works or that the Docker container runs correctly.

---

## 12. AI-Assisted Development

Describe one AI suggestion you accepted or adapted during the project.

How did you verify that the suggestion was appropriate?

**Response:**

I accepted AI's suggestion to have choose_recipe() return the selected recipe. This let option 4 display the original recipe and option 7 use the same picker to scale it.

I checked both options in Docker. That confirmed the change worked for both menu options.

---

## 13. AI Judgment

Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification.

Why?

**Response:**

I changed AI's suggested menu layout. It wanted to keep exit at option 5 and adding the new features below it. I wanted exit to stay last for stylization and simplicity.

---

## 14. Security & Privacy

Identify one security or privacy risk you checked for in your project.

What did you do to reduce that risk?

**Response:**

## 14. Security & Privacy

**Response:**

Files in .venv/ can contain private details like local folder paths. I checked that .gitignore excludes venv/ and confirmed Git wasn't tracking any files in it.

---

## 15. Professional Handoff

Imagine another developer clones your repository tomorrow and you are unavailable to help them.

What parts of your repository would help them understand, run, test, and continue the project?

**Response:**

Another developer can use my README to set up the project, run the planner locally or with Docker, and run the tests. My GitHub Issues and pull requests explain why I made each change.

---

## 16. Final Self-Assessment

What part of the project are you most proud of?

If you had one additional week, what would you improve first and why?

**Response:**

I am most proud of hte serving size feature. If i had one more week, I would add automated etests for the emnu. This would give me more testing that would help me better test the branches the user follows.
