# ue19-lab-05

Petite application Python 3 qui interroge l'API publique [JokeAPI](https://v2.jokeapi.dev/) avec la librairie `requests` et affiche une blague.

## Contenu
- `app.py` : le programme qui interroge l'API
- `requirements.txt` : dépendances (requests)
- `Dockerfile` : construit l'image du conteneur qui exécute `app.py`

## Lancer en local
```
pip install -r requirements.txt
python app.py
```

## Lancer avec Docker
```
docker build -t jokes-app .
docker run --rm jokes-app
```
