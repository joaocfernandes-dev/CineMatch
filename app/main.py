
from fastapi import FastAPI, HTTPException
from app.recommender import MovieRecommender
from app.models import UserCreate, MovieCreate, PreferencesUpdate
import pandas as pd

app = FastAPI(
    title="CineMatch API",
    description="Sistema inteligente de recomendação de filmes utilizando MovieLens.",
    version="1.0.0"
)

# Inicializar o sistema de recomendação
model = MovieRecommender()

# Armazenamento inicial dos usuários
users = {
    int(user_id): f"Usuario {user_id}"
    for user_id in model.ratings["userId"].unique()
}


@app.get("/")
def home():
    return {
        "message": "Bem-vindo ao CineMatch!",
        "status": "API funcionando"
    }


@app.post("/users")
def create_user(user: UserCreate):

    new_id = max(users.keys(), default=0) + 1

    users[new_id] = user.name

    return {
        "message": "Usuario cadastrado com sucesso!",
        "userId": new_id,
        "name": user.name
    }


@app.post("/movies")
def create_movie(movie: MovieCreate):

    try:
        movie_id = model.add_movie(movie.title, movie.genres)

        return {
            "message": "Filme cadastrado com sucesso!",
            "movieId": movie_id,
            "title": movie.title
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.put("/users/{user_id}/preferences")
def update_preferences(user_id: int, preferences: PreferencesUpdate):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado.")

    if not preferences.ratings:
        raise HTTPException(status_code=400, detail="Informe ao menos uma avaliacao.")

    for rating in preferences.ratings:

        if rating.movieId not in model.movies["movieId"].values:
            raise HTTPException(
                status_code=404,
                detail=f"Filme {rating.movieId} nao encontrado."
            )

    new_ratings = pd.DataFrame([
        {
            "userId": user_id,
            "movieId": rating.movieId,
            "rating": rating.rating,
            "timestamp": 0
        }
        for rating in preferences.ratings
    ])

    model.ratings = pd.concat(
        [model.ratings, new_ratings],
        ignore_index=True
    )

    return {
        "message": "Preferencias atualizadas com sucesso!",
        "userId": user_id,
        "ratings_added": len(new_ratings)
    }


@app.get("/recommendations/{user_id}")
def get_recommendations(user_id: int, limit: int = 10):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado.")

    try:
        result = model.recommend_for_user(user_id, limit)

        return result.to_dict(orient="records")

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/movies/{movie_id}/similar")
def get_similar_movies(movie_id: int, limit: int = 10):

    try:
        result = model.get_similar_movies(movie_id, limit)

        return result.to_dict(orient="records")

    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
