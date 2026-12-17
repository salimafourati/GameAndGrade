# GAME & GRADE - REGRESSION LINEAIRE


import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression

from sklearn.model_selection import (
    train_test_split,
    cross_validate,
    KFold
)

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

from sklearn.pipeline import Pipeline

from src.data_preprocessing import creer_preprocesseur

from src.feature_selection import definir_configurations
def preparer_regression(df):

    X = df.drop(
        columns=[
            "student_id",
            "grades",
            "performance_level"
        ],
        errors="ignore"
    )

    y = df["grades"]

    return X, y
def separer_donnees_regression(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42
    )

    return X_train, X_test, y_train, y_test
def comparer_configurations_regression(
        X_train, y_train):

    configurations = definir_configurations(
        X_train
    )

    cv = KFold(
        n_splits=4,
        shuffle=True,
        random_state=42
    )

    metriques = {
        "r2": "r2",
        "mae": "neg_mean_absolute_error",
        "rmse": "neg_root_mean_squared_error"
    }

    resultats = []

    for nom, colonnes in configurations.items():

        print("Evaluation :", nom)

        pipeline = Pipeline([
            (
                "pretraitement",
                creer_preprocesseur(colonnes)
            ),
            (
                "modele",
                LinearRegression()
            )
        ])

        scores = cross_validate(
            pipeline,
            X_train[colonnes],
            y_train,
            cv=cv,
            scoring=metriques,
            n_jobs=-1
        )

        resultats.append({

            "Configuration": nom,

            "Nombre de variables": len(colonnes),

            "R2 moyen":
                scores["test_r2"].mean(),

            "MAE moyenne":
                -scores["test_mae"].mean(),

            "RMSE moyenne":
                -scores["test_rmse"].mean(),

            "Ecart-type R2":
                scores["test_r2"].std()
        })

    tableau = pd.DataFrame(resultats)

    return tableau.sort_values(
        by="R2 moyen",
        ascending=False
    ).reset_index(drop=True)
def entrainer_regression(X_train, y_train):

    pipeline = Pipeline([
        (
            "pretraitement",
            creer_preprocesseur(
                X_train.columns.tolist()
            )
        ),
        (
            "modele",
            LinearRegression()
        )
    ])

    pipeline.fit(X_train, y_train)

    return pipeline
def evaluer_regression(
        modele, X_test, y_test):

    y_pred = modele.predict(X_test)

    r2 = r2_score(y_test, y_pred)

    mae = mean_absolute_error(
        y_test,
        y_pred
    )

    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            y_pred
        )
    )

    resultats = pd.DataFrame([{
        "Modele": "Regression lineaire",
        "R2": r2,
        "MAE": mae,
        "RMSE": rmse
    }])

    return resultats, y_pred
def afficher_coefficients_regression(pipeline):

    preprocesseur = pipeline.named_steps[
        "pretraitement"
    ]

    modele = pipeline.named_steps[
        "modele"
    ]

    noms_variables = (
        preprocesseur.get_feature_names_out()
    )

    tableau = pd.DataFrame({

        "Variable": noms_variables,

        "Coefficient": modele.coef_
    })

    tableau["Coefficient absolu"] = abs(
        tableau["Coefficient"]
    )

    return tableau.sort_values(
        by="Coefficient absolu",
        ascending=False
    ).reset_index(drop=True)