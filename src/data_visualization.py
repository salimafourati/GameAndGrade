# GAME & GRADE - VISUALISATION DES DONNEES

from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Dossier pour enregistrer les figures
FIGURES_DIR = Path(__file__).resolve().parent.parent / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def distribution_notes(df):
    plt.figure(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="grades",
        bins=30,
        kde=True
    )

    plt.title("Distribution des notes des étudiants")
    plt.xlabel("Notes académiques")
    plt.ylabel("Nombre d'étudiants")
    plt.tight_layout()

    plt.savefig(FIGURES_DIR / "04_distribution_notes.png", dpi=300)
    plt.show()


def distribution_gaming(df):
    plt.figure(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="gaming_hours",
        bins=25,
        kde=True
    )

    plt.title("Distribution des heures de gaming")
    plt.xlabel("Heures de gaming")
    plt.ylabel("Nombre d'étudiants")
    plt.tight_layout()

    plt.savefig(FIGURES_DIR / "05_distribution_gaming.png", dpi=300)
    plt.show()


def distribution_etude(df):
    plt.figure(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="study_hours",
        bins=25,
        kde=True
    )

    plt.title("Distribution des heures d'étude")
    plt.xlabel("Heures d'étude")
    plt.ylabel("Nombre d'étudiants")
    plt.tight_layout()

    plt.savefig(FIGURES_DIR / "06_distribution_etude.png", dpi=300)
    plt.show()

def tracer_relation(df, variable, titre, xlabel, fichier, couleur):

    plt.figure(figsize=(10, 6))

    correlation = df[variable].corr(df["grades"])

    sns.regplot(
        data=df,
        x=variable,
        y="grades",
        scatter_kws={
            "alpha": 0.15,
            "s": 12,
            "color": couleur
        },
        line_kws={
            "color": "#D81B60",
            "linewidth": 3
        },
        ci=None
    )

    plt.title(
        f"{titre}\nCorrélation de Pearson : {correlation:.3f}",
        fontsize=15,
        fontweight="bold"
    )

    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel("Notes académiques", fontsize=12)

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / fichier, dpi=300)
    plt.show()
    plt.close()


def relation_gaming_notes(df):
    tracer_relation(
        df,
        "gaming_hours",
        "Gaming et performances académiques",
        "Heures de gaming",
        "07_gaming_notes.png",
        "#9B59B6"
    )


def relation_etude_notes(df):
    tracer_relation(
        df,
        "study_hours",
        "Temps d'étude et performances académiques",
        "Heures d'étude",
        "08_etude_notes.png",
        "#3498DB"
    )


def relation_sommeil_notes(df):
    tracer_relation(
        df,
        "sleep_hours",
        "Sommeil et performances académiques",
        "Heures de sommeil",
        "09_sommeil_notes.png",
        "#F39C12"
    )


def relation_assiduite_notes(df):
    tracer_relation(
        df,
        "attendance",
        "Assiduité et performances académiques",
        "Assiduité (%)",
        "10_assiduite_notes.png",
        "#16A085"
    )

# MATRICE DE CORRELATION

def matrice_correlation(df):

    # Sélection des variables numériques
    df_numerique = df.select_dtypes(include="number")

    # Exclusion de l'identifiant étudiant
    df_numerique = df_numerique.drop(columns=["student_id"])

    # Calcul de la matrice de corrélation
    correlation = df_numerique.corr()

    plt.figure(figsize=(13, 10))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1,
        center=0,
        linewidths=0.5,
        square=True,
        annot_kws={"size": 11}
    )

    plt.title(
        "Matrice de corrélation des variables numériques",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "11_matrice_correlation.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()

    return correlation
def correlation_avec_notes(correlation):

    valeurs = correlation["grades"].drop("grades")

    valeurs = valeurs.loc[
        valeurs.abs().sort_values(ascending=False).index
    ]

    couleurs = [
        "#E76F91" if v < 0 else "#7665B5"
        for v in valeurs
    ]

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        x=valeurs.values,
        y=valeurs.index,
        hue=valeurs.index,
        palette=couleurs,
        legend=False
    )

    plt.axvline(0, color="black", linewidth=1)

    for conteneur in ax.containers:
        ax.bar_label(
            conteneur,
            fmt="%.2f",
            padding=4
        )

    plt.xlim(-1.1, 1.1)

    plt.title(
        "Corrélation des caractéristiques avec les notes",
        fontsize=15,
        fontweight="bold"
    )

    plt.xlabel("Coefficient de corrélation de Pearson")
    plt.ylabel("Caractéristiques")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "12_correlation_notes.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()

    # DISTRIBUTION DES VARIABLES CATEGORIELLES

def distribution_categorielle(df, variable, titre, fichier):

        plt.figure(figsize=(9, 5))

        ax = sns.countplot(
            data=df,
            x=variable,
            hue=variable,
            palette=["#7665B5", "#E76F91", "#F5AD76"],
            legend=False
        )

        for conteneur in ax.containers:
            ax.bar_label(conteneur, padding=4)

        plt.title(titre, fontsize=15, fontweight="bold")
        plt.xlabel(variable)
        plt.ylabel("Nombre d'étudiants")
        plt.margins(y=0.15)
        plt.tight_layout()

        plt.savefig(
            FIGURES_DIR / fichier,
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()
        plt.close()

        # VARIABLES CATEGORIELLES ET NOTES

def notes_par_categorie(df, variable, titre, fichier):

            plt.figure(figsize=(9, 5))

            ax = sns.barplot(
                data=df,
                x=variable,
                y="grades",
                hue=variable,
                palette=["#7665B5", "#E76F91", "#F5AD76"],
                legend=False,
                errorbar=None
            )

            for conteneur in ax.containers:
                ax.bar_label(
                    conteneur,
                    fmt="%.2f",
                    padding=4
                )

            plt.title(titre, fontsize=15, fontweight="bold")
            plt.xlabel(variable)
            plt.ylabel("Moyenne des notes")
            plt.margins(y=0.15)
            plt.tight_layout()

            plt.savefig(
                FIGURES_DIR / fichier,
                dpi=300,
                bbox_inches="tight"
            )

            plt.show()
            plt.close()


def comparaison_optimisation_modeles(comparaison):

                donnees = comparaison.melt(
                    id_vars="Modele",
                    value_vars=[
                        "F1-score macro avant",
                        "F1-score macro apres"
                    ],
                    var_name="Version",
                    value_name="F1-score"
                )

                donnees["Version"] = donnees["Version"].replace({
                    "F1-score macro avant": "Avant optimisation",
                    "F1-score macro apres": "Apres optimisation"
                })

                donnees["F1-score"] *= 100

                plt.figure(figsize=(10, 6))

                ax = sns.barplot(
                    data=donnees,
                    x="Modele",
                    y="F1-score",
                    hue="Version",
                    palette=["#E76F91", "#7665B5"]
                )

                for conteneur in ax.containers:
                    ax.bar_label(
                        conteneur,
                        fmt="%.2f%%",
                        padding=4
                    )

                plt.title(
                    "Performances avant et apres optimisation",
                    fontsize=15,
                    fontweight="bold"
                )

                plt.xlabel("Modeles de classification")
                plt.ylabel("F1-score macro (%)")

                plt.ylim(0, 110)

                plt.legend(
                    title="",
                    loc="upper center",
                    ncol=2
                )

                plt.tight_layout()

                plt.savefig(
                    FIGURES_DIR / "25_comparaison_optimisation.png",
                    dpi=300,
                    bbox_inches="tight"
                )

                plt.show()
                plt.close()

def afficher_matrices_confusion(matrices):

                    classes = ["Low", "Medium", "High"]

                    ordre = ["KNN", "SVM", "MLP"]

                    fig, axes = plt.subplots(
                        1, 3,
                        figsize=(17, 5)
                    )

                    maximum = max(
                        matrice.max()
                        for matrice in matrices.values()
                    )

                    for ax, nom in zip(axes, ordre):
                        sns.heatmap(
                            matrices[nom],
                            annot=True,
                            fmt="d",
                            cmap="Purples",
                            xticklabels=classes,
                            yticklabels=classes,
                            square=True,
                            cbar=False,
                            vmin=0,
                            vmax=maximum,
                            linewidths=0.5,
                            ax=ax
                        )

                        ax.set_title(
                            nom,
                            fontsize=14,
                            fontweight="bold"
                        )

                        ax.set_xlabel("Classe predite")
                        ax.set_ylabel("Classe reelle")

                    fig.suptitle(
                        "Matrices de confusion des modeles optimises",
                        fontsize=17,
                        fontweight="bold"
                    )

                    plt.tight_layout()

                    plt.savefig(
                        FIGURES_DIR / "27_matrices_confusion.png",
                        dpi=300,
                        bbox_inches="tight"
                    )

                    plt.show()
                    plt.close()
def visualiser_regression(y_test, y_pred):

    erreurs = y_test.to_numpy() - y_pred

    fig, axes = plt.subplots(
        1, 2,
        figsize=(14, 5)
    )

    # Graphique 1 : notes reelles et predites

    sns.scatterplot(
        x=y_test.to_numpy(),
        y=y_pred,
        color="#7665B5",
        alpha=0.4,
        s=20,
        ax=axes[0]
    )

    minimum = min(y_test.min(), y_pred.min())
    maximum = max(y_test.max(), y_pred.max())

    axes[0].plot(
        [minimum, maximum],
        [minimum, maximum],
        color="#E76F91",
        linestyle="--",
        linewidth=2,
        label="Prediction parfaite"
    )

    axes[0].set_title(
        "Notes reelles vs notes predites"
    )

    axes[0].set_xlabel("Notes reelles")
    axes[0].set_ylabel("Notes predites")
    axes[0].legend()

    # Graphique 2 : distribution des erreurs

    sns.histplot(
        erreurs,
        bins=30,
        kde=True,
        color="#7665B5",
        ax=axes[1]
    )

    axes[1].axvline(
        0,
        color="#E76F91",
        linestyle="--",
        linewidth=2
    )

    axes[1].set_title(
        "Distribution des erreurs"
    )

    axes[1].set_xlabel(
        "Note reelle - Note predite"
    )

    axes[1].set_ylabel("Effectif")

    fig.suptitle(
        "Evaluation de la regression lineaire",
        fontsize=16,
        fontweight="bold"
    )

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "29_evaluation_regression.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()
def visualiser_choix_k(resultats):

    fig, axes = plt.subplots(
        1, 2,
        figsize=(13, 5)
    )

    sns.lineplot(
        data=resultats,
        x="K",
        y="Inertie",
        marker="o",
        color="#7665B5",
        ax=axes[0]
    )

    axes[0].set_title("Methode du coude")
    axes[0].set_xlabel("Nombre de clusters")
    axes[0].set_ylabel("Inertie")

    sns.lineplot(
        data=resultats,
        x="K",
        y="Silhouette",
        marker="o",
        color="#E76F91",
        ax=axes[1]
    )

    axes[1].set_title("Score de silhouette")
    axes[1].set_xlabel("Nombre de clusters")
    axes[1].set_ylabel("Silhouette")

    for ax in axes:
        ax.set_xticks(resultats["K"])

    fig.suptitle(
        "Recherche du nombre optimal de clusters",
        fontsize=16,
        fontweight="bold"
    )

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "31_choix_clusters.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()
from scipy.cluster.hierarchy import dendrogram


def visualiser_dendrogramme(matrice_linkage):

    plt.figure(figsize=(12, 6))

    dendrogram(
        matrice_linkage,
        truncate_mode="lastp",
        p=20,
        show_leaf_counts=True,
        leaf_rotation=0,
        leaf_font_size=10
    )

    plt.title(
        "Dendrogramme de la CAH - Methode Ward",
        fontsize=15,
        fontweight="bold"
    )

    plt.xlabel("Observations ou groupes fusionnes")
    plt.ylabel("Distance de fusion")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "32_dendrogramme_cah.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()
def visualiser_profils_clusters(
        X_scaled,
        labels,
        variables):

    donnees = pd.DataFrame(
        X_scaled,
        columns=variables
    )

    donnees["Cluster"] = labels

    profils = donnees.groupby(
        "Cluster"
    ).mean()

    plt.figure(figsize=(11, 5))

    sns.heatmap(
        profils,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        linewidths=0.5
    )

    plt.title(
        "Profils comportementaux des clusters",
        fontsize=15,
        fontweight="bold"
    )

    plt.xlabel("Caracteristiques standardisees")
    plt.ylabel("Clusters")

    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "33_profils_clusters.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()