
import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:

    def __init__(self, movies_path="data/movies.csv",
                 ratings_path="data/ratings.csv"):

        # Carregar os dados
        self.movies = pd.read_csv(movies_path)
        self.ratings = pd.read_csv(ratings_path)

        # Preparar os gêneros dos filmes
        self.movies["genres_list"] = self.movies["genres"].apply(
            lambda x: x.split("|") if x != "(no genres listed)" else []
        )

        # Transformar gêneros em dados numéricos
        self.encoder = MultiLabelBinarizer()

        genre_matrix = self.encoder.fit_transform(
            self.movies["genres_list"]
        )

        # Calcular similaridade entre os filmes
        self.similarity = cosine_similarity(genre_matrix)

        self.similarity_df = pd.DataFrame(
            self.similarity,
            index=self.movies["movieId"],
            columns=self.movies["movieId"]
        )

        print("CineMatch: modelo de recomendação carregado!")

    def get_similar_movies(self, movie_id, top_n=10):

        if movie_id not in self.similarity_df.index:
            raise ValueError("Filme não encontrado.")

        scores = self.similarity_df[movie_id]

        similar_ids = scores.drop(movie_id).nlargest(top_n).index

        recommendations = self.movies[
            self.movies["movieId"].isin(similar_ids)
        ].copy()

        recommendations["similarity"] = recommendations["movieId"].map(
            scores
        )

        return recommendations.sort_values(
            "similarity", ascending=False
        )[["movieId", "title", "genres", "similarity"]]

    def recommend_for_user(self, user_id, top_n=10):

        user_ratings = self.ratings[
            self.ratings["userId"] == user_id
        ]

        if user_ratings.empty:
            raise ValueError("Usuário não encontrado ou sem avaliações.")

        # Considerar a preferência positiva ou negativa do usuário
        user_ratings = user_ratings.copy()
        user_ratings["weight"] = user_ratings["rating"] - 3.0

        rated_ids = user_ratings["movieId"].tolist()

        # Calcular pontuação personalizada para cada filme
        scores = pd.Series(0.0, index=self.similarity_df.index)

        total_weight = user_ratings["weight"].abs().sum()

        if total_weight == 0:
            raise ValueError("Não foi possível identificar preferências.")

        for _, row in user_ratings.iterrows():

            movie_id = row["movieId"]
            weight = row["weight"]

            scores += self.similarity_df[movie_id] * weight

        scores = scores / total_weight

        # Excluir filmes que o usuário já avaliou
        scores = scores.drop(
            labels=rated_ids, errors="ignore"
        )

        recommended_ids = scores.nlargest(top_n).index

        recommendations = self.movies[
            self.movies["movieId"].isin(recommended_ids)
        ].copy()

        recommendations["score"] = recommendations["movieId"].map(scores)

        return recommendations.sort_values(
            "score", ascending=False
        )[["movieId", "title", "genres", "score"]]


    def add_movie(self, title, genres):

        new_id = int(self.movies["movieId"].max()) + 1

        new_movie = pd.DataFrame([{
            "movieId": new_id,
            "title": title,
            "genres": genres
        }])

        self.movies = pd.concat(
            [self.movies, new_movie],
            ignore_index=True
        )

        self.movies["genres_list"] = self.movies["genres"].apply(
            lambda x: x.split("|") if x != "(no genres listed)" else []
        )

        genre_matrix = self.encoder.fit_transform(
            self.movies["genres_list"]
        )

        self.similarity = cosine_similarity(genre_matrix)

        self.similarity_df = pd.DataFrame(
            self.similarity,
            index=self.movies["movieId"],
            columns=self.movies["movieId"]
        )

        return new_id
