import os
import logging

# Configuration du logger pour tracer les anomalies dans erreurs.log
logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="[%(asctime)s] %(levelname)s - %(message)s"
)


class CsvException(Exception):
    # Exception de base pour toutes les erreurs liees au CSV
    pass


class FichierIntrouvableException(CsvException):
    # Levee lorsque le fichier CSV n'existe pas
    pass


class LigneInvalideException(CsvException):
    # Levee lorsqu'une ligne n'a pas exactement 3 colonnes ou un prix non numerique
    pass


class PrixNegatifException(CsvException):
    # Levee lorsque le prix est negatif ou nul
    pass


def charger_csv(chemin):
    # Verification de l'existence du fichier
    if not os.path.isfile(chemin):
        msg = f"Fichier introuvable : {chemin}"
        logging.error(msg)
        raise FichierIntrouvableException(msg)

    articles = []

    with open(chemin, "r", encoding="utf-8") as fichier:
        for numero_ligne, ligne in enumerate(fichier, start=1):
            ligne_propre = ligne.strip()

            # Ignorer les lignes vides
            if not ligne_propre:
                continue

            # Ignorer l'eventuelle ligne d'en-tete
            if numero_ligne == 1 and ligne_propre.lower() == "id;nom;prix":
                continue

            colonnes = ligne_propre.split(";")

            # Controle du nombre exact de colonnes (id;nom;prix)
            if len(colonnes) != 3:
                msg = f"Ligne {numero_ligne} invalide : 3 colonnes attendues ({len(colonnes)} trouvees)."
                logging.error(msg)
                raise LigneInvalideException(msg)

            id_art, nom_art, prix_str = [c.strip() for c in colonnes]

            # Verification que le prix est convertible en float
            try:
                prix = float(prix_str)
            except ValueError:
                msg = f"Ligne {numero_ligne} invalide : le prix '{prix_str}' n'est pas numerique."
                logging.error(msg)
                raise LigneInvalideException(msg)

            # Verification que le prix est strictement positif
            if prix <= 0:
                msg = f"Ligne {numero_ligne} invalide : le prix ({prix}) doit etre strictement positif."
                logging.error(msg)
                raise PrixNegatifException(msg)

            articles.append({
                "id": id_art,
                "nom": nom_art,
                "prix": prix
            })

    return articles
