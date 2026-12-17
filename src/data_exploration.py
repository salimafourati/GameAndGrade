

# GAME & GRADE - EXPLORATION DES DONNEES


def afficher_dimensions(df):
    print("Nombre de lignes :", df.shape[0])
    print("Nombre de colonnes :", df.shape[1])


def afficher_informations(df):
    print("Informations generales du dataset :")
    df.info()


def afficher_statistiques(df):
    return df.describe(include="all")


def verifier_valeurs_manquantes(df):
    return df.isnull().sum()


def verifier_doublons(df):
    return df.duplicated().sum()
def statistiques_par_categorie(df, variable):

    return df.groupby(variable)["grades"].agg(
        Effectif="count",
        Moyenne="mean",
        Ecart_type="std"
    ).round(2)
