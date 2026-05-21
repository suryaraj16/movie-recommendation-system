import pandas as pd
import streamlit as st

# Load movie dataset
movies = pd.read_csv("movies.csv")

# Title
st.title("Movie Recommendation System")

# User input
movie_name = st.text_input("Enter a movie name")

# Recommendation button
if st.button("Recommend"):

    # Find movie
    matched_movie = movies[
        movies['movie'].str.lower() == movie_name.lower()
    ]

    # If movie exists
    if not matched_movie.empty:

        # Get genre
        genre = matched_movie.iloc[0]['genre']

        # Recommend movies with same genre
        recommendations = movies[
            (movies['genre'] == genre) &
            (movies['movie'].str.lower() != movie_name.lower())
        ]

        st.subheader("Recommended Movies:")

        # Display recommendations
        for movie in recommendations['movie']:
            st.write(movie)

    else:
        st.error("Movie not found")