# GAME & GRADE - PRETRAITEMENT DES DONNEES

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import (
    OneHotEncoder,
    OrdinalEncoder,
    StandardScaler
)

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


def detecter_valeurs_aberrantes(df):

    anomalies = {
        "Notes négatives":
            df["grades"] < 0,

        "Notes supérieures à 100":
            df["grades"] > 100,

        "Scores d'addiction négatifs":
            df["addiction_score"] < 0,

        "Assiduité invalide":
            (df["attendance"] < 0) |
            (df["attendance"] > 100),

        "Heures de gaming invalides":
            (df["gaming_hours"] < 0) |
            (df["gaming_hours"] > 24),

        "Heures d'étude invalides":
            (df["study_hours"] < 0) |
            (df["study_hours"] > 24),

        "Heures de sommeil invalides":
            (df["sleep_hours"] < 0) |
            (df["sleep_hours"] > 24),

        "Temps de réaction invalide":
            df["reaction_time_ms"] <= 0
    }

    resultats = []

    for anomalie, condition in anomalies.items():

        nombre = condition.sum()

        resultats.append({
            "Anomalie": anomalie,
            "Nombre": nombre,
            "Pourcentage (%)": round(
                nombre / len(df) * 100, 2
            )
        })

    return pd.DataFrame(resultats)
def traiter_valeurs_aberrantes(df):

    df_clean = df.copy()

    condition = (
        (df_clean["grades"] >= 0) &
        (df_clean["grades"] <= 100) &
        (df_clean["addiction_score"] >= 0)
    )

    df_clean = df_clean[condition]

    df_clean = df_clean.reset_index(drop=True)

    return df_clean
def supprimer_identifiant(df):

    df_model = df.copy()

    df_model = df_model.drop(
        columns=["student_id"]
    )

    return df_model
def creer_variable_cible(df):

    df_classification = df.copy()

    df_classification["performance_level"] = pd.cut(
        df_classification["grades"],
        bins=[0, 50, 75, float("inf")],
        labels=["Low", "Medium", "High"],
        right=False
    )

    return df_classification
def preparer_classification(df):

    X = df.drop(
        columns=["grades", "performance_level"]
    )

    y = df["performance_level"]

    return X, y
def separer_donnees(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test
def creer_preprocesseur(colonnes=None):

    variables_numeriques = [
        "age",
        "gaming_hours",
        "study_hours",
        "sleep_hours",
        "attendance",
        "social_activity",
        "device_usage",
        "reaction_time_ms",
        "addiction_score"
    ]

    variables_nominales = [
        "gender",
        "gaming_genre"
    ]

    variables_ordinales = [
        "stress_level"
    ]

    if colonnes is not None:

        variables_numeriques = [
            col for col in variables_numeriques
            if col in colonnes
        ]

        variables_nominales = [
            col for col in variables_nominales
            if col in colonnes
        ]

        variables_ordinales = [
            col for col in variables_ordinales
            if col in colonnes
        ]

    pipeline_ordinal = Pipeline([
        (
            "encodage",
            OrdinalEncoder(
                categories=[["Low", "Medium", "High"]]
            )
        ),
        (
            "standardisation",
            StandardScaler()
        )
    ])

    preprocesseur = ColumnTransformer(
        transformers=[
            (
                "num",
                StandardScaler(),
                variables_numeriques
            ),
            (
                "nom",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False
                ),
                variables_nominales
            ),
            (
                "ord",
                pipeline_ordinal,
                variables_ordinales
            )
        ]
    )

    return preprocesseur
def transformer_donnees(
        preprocesseur, X_train, X_test):

    X_train_processed = preprocesseur.fit_transform(
        X_train
    )

    X_test_processed = preprocesseur.transform(
        X_test
    )

    noms_variables = (
        preprocesseur.get_feature_names_out()
    )

    X_train_processed = pd.DataFrame(
        X_train_processed,
        columns=noms_variables,
        index=X_train.index
    )

    X_test_processed = pd.DataFrame(
        X_test_processed,
        columns=noms_variables,
        index=X_test.index
    )

    return X_train_processed, X_test_processed


