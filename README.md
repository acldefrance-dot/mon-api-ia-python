# Mon API Backend IA (Python & FastAPI)

Premier projet d'architecture backend conçu dans le cadre de ma reconversion en **AI Engineering**. 
Cette API REST permet de recevoir des requêtes utilisateurs, de valider leur format et de sauvegarder l'historique des échanges en base de données.

## Technologies utilisées
* **Python 3**
* **FastAPI & Uvicorn** (Création de l'API REST et documentation Swagger)
* **Pydantic** (Validation stricte des schémas JSON)
* **SQLite** (Persistance de l'historique des conversations en SQL)

## Fonctionnalités
* `POST /ask` : Reçoit une question au format JSON, génère une réponse et l'enregistre en base de données.
* `GET /historique` : Récupère l'ensemble des échanges sauvegardés.

## Prochaine étape
* Connexion à un modèle de langage (LLM via API Mistral / OpenAI) pour remplacer la réponse simulée.
