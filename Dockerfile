FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app.py recipe_utils.py config.json recipes.json ./

CMD ["python", "app.py"]
