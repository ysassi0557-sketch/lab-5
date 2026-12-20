from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    CsvException
)


def main():
    chemin_fichier = "articles.csv"

    try:
        liste_articles = charger_csv(chemin_fichier)
        print("Import reussi ! Articles charges :")
        for art in liste_articles:
            print(f" - [{art['id']}] {art['nom']} : {art['prix']:.2f} EUR")
    except FichierIntrouvableException as e:
        print(f"Erreur fichier : {e}")
    except LigneInvalideException as e:
        print(f"Erreur format CSV : {e}")
    except PrixNegatifException as e:
        print(f"Erreur prix : {e}")
    except CsvException as e:
        print(f"Erreur CSV generale : {e}")


if __name__ == "__main__":
    main()
