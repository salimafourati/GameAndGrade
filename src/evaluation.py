# ==========================================
# GAME & GRADE - EVALUATION DES MODELES
# ==========================================

import pandas as pd
import time

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
def evaluer_modeles_finaux(
        modeles, X_test, y_test):

    resultats = []
    predictions = {}
    matrices = {}
    rapports = {}

    classes = ["Low", "Medium", "High"]

    for nom, modele in modeles.items():

        print("Evaluation du modele :", nom)

        debut = time.perf_counter()

        y_pred = modele.predict(X_test)

        duree = time.perf_counter() - debut

        predictions[nom] = y_pred

        matrices[nom] = confusion_matrix(
            y_test,
            y_pred,
            labels=classes
        )

        rapports[nom] = classification_report(
            y_test,
            y_pred,
            labels=classes,
            output_dict=True,
            zero_division=0
        )

        resultats.append({

            "Modele": nom,

            "Accuracy": accuracy_score(
                y_test, y_pred
            ),

            "Precision macro": precision_score(
                y_test,
                y_pred,
                average="macro",
                zero_division=0
            ),

            "Recall macro": recall_score(
                y_test,
                y_pred,
                average="macro",
                zero_division=0
            ),

            "F1-score macro": f1_score(
                y_test,
                y_pred,
                average="macro",
                zero_division=0
            ),

            "Temps prediction (s)": duree
        })

    tableau = pd.DataFrame(resultats)

    tableau = tableau.sort_values(
        by="F1-score macro",
        ascending=False
    ).reset_index(drop=True)

    return tableau, predictions, matrices, rapports
def comparer_cv_test(
        resultats_optimises,
        resultats_finaux):

    cv = resultats_optimises[
        ["Modele", "Accuracy", "F1-score macro"]
    ]

    test = resultats_finaux[
        ["Modele", "Accuracy", "F1-score macro"]
    ]

    comparaison = pd.merge(
        cv,
        test,
        on="Modele",
        suffixes=(" CV", " Test")
    )

    comparaison["Ecart F1 (points)"] = (
        comparaison["F1-score macro CV"] -
        comparaison["F1-score macro Test"]
    ) * 100

    return comparaison