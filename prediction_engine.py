
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "model_exports"

model = joblib.load(
    MODEL_DIR / "final_revenue_model.joblib"
)

model_features = list(joblib.load(
    MODEL_DIR / "final_model_features.joblib"
))

historical_medians = joblib.load(
    MODEL_DIR / "historical_medians.joblib"
)


def predict_movie_revenue(movie_df):

    if list(movie_df.columns) != model_features:
        raise ValueError("Incorrect feature order.")

    if movie_df.shape != (1, 33):
        raise ValueError("Expected 33 model features.")

    if not np.isfinite(movie_df.to_numpy()).all():
        raise ValueError("Invalid input values.")

    predicted_log_revenue = model.predict(movie_df)[0]

    predicted_revenue = np.expm1(
        predicted_log_revenue
    )

    if not np.isfinite(predicted_revenue):
        raise ValueError("Invalid revenue prediction.")

    return max(0.0, float(predicted_revenue))

def prepare_movie_input(
    budget,
    runtime,
    release_year,
    genres,
    cast_size,
    crew_size,
    director_count,
    historical_data=None
):

    # Initialize all model features
    movie = dict.fromkeys(model_features, 0)

    # Production information
    movie["budget"] = budget
    movie["runtime"] = runtime
    movie["release_year"] = release_year
    movie["cast_size"] = cast_size
    movie["crew_size"] = crew_size
    movie["director_count"] = director_count

    # Encode movie genres
    genre_features = list(model_features)[3:22]

    for genre in genres:
        if genre not in genre_features:
            raise ValueError(f"Unknown genre: {genre}")
        movie[genre] = 1

    # Prepare historical features
    history = pd.Series(
        np.nan,
        index=historical_medians.index,
        dtype=float
    )

    if historical_data is not None:
        for key, value in historical_data.items():
            if key not in history.index:
                raise ValueError(f"Unknown feature: {key}")
            history[key] = value

    # Identify missing revenue history
    for role in ["actor", "director"]:
        revenue_key = f"{role}_avg_log_revenue"

        history[f"{revenue_key}_missing"] = int(
            pd.isna(history[revenue_key])
        )

    # Apply saved training medians
    history = history.fillna(historical_medians)

    movie.update(history.to_dict())

    # Create model-ready DataFrame
    movie_df = pd.DataFrame(
        [movie], columns=model_features
    )

    assert movie_df.shape == (1, 33)
    assert not movie_df.isna().any().any()

    return movie_df

