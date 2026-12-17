# GAME & GRADE - CLUSTERING

import pandas as pd
import numpy as np

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    adjusted_rand_score
)

from sklearn.pipeline import Pipeline

from scipy.cluster.hierarchy import (
    linkage,
    fcluster
)
def preparer_clustering(df):

    variables = [
        "gaming_hours",
        "study_hours",
        "sleep_hours",
        "attendance",
        "social_activity",
        "addiction_score"
    ]

    X = df[variables].copy()

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    return X, X_scaled, scaler
def rechercher_nombre_clusters(X_scaled):

    resultats = []

    for k in range(2, 9):

        modele = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        labels = modele.fit_predict(X_scaled)

        silhouette = silhouette_score(
            X_scaled,
            labels
        )

        resultats.append({
            "K": k,
            "Inertie": modele.inertia_,
            "Silhouette": silhouette
        })

    return pd.DataFrame(resultats)
def appliquer_kmeans(X_scaled, k):

    modele = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = modele.fit_predict(X_scaled)

    return modele, labels
def appliquer_cah(X_scaled, k):

    matrice_linkage = linkage(
        X_scaled,
        method="ward"
    )

    labels = fcluster(
        matrice_linkage,
        t=k,
        criterion="maxclust"
    )

    return matrice_linkage, labels
def comparer_clustering(
        X_scaled,
        labels_kmeans,
        labels_cah):

    resultats = []

    methodes = {
        "KMeans": labels_kmeans,
        "CAH": labels_cah
    }

    for nom, labels in methodes.items():

        nombre = len(np.unique(labels))

        resultats.append({

            "Methode": nom,

            "Nombre de clusters": nombre,

            "Silhouette": silhouette_score(
                X_scaled, labels
            ),

            "Davies-Bouldin": davies_bouldin_score(
                X_scaled, labels
            )
        })

    return pd.DataFrame(resultats)
def analyser_profils(df, colonne_cluster):

    profils = df.groupby(
        colonne_cluster
    ).agg(

        Effectif=("grades", "size"),

        Gaming=("gaming_hours", "mean"),

        Etude=("study_hours", "mean"),

        Sommeil=("sleep_hours", "mean"),

        Assiduite=("attendance", "mean"),

        Activite_sociale=("social_activity", "mean"),

        Addiction=("addiction_score", "mean"),

        Note_moyenne=("grades", "mean")
    )

    profils["Pourcentage"] = (
        profils["Effectif"] / len(df)
    ) * 100

    return profils.round(2)