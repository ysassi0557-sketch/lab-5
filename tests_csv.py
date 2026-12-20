import os
import tempfile
import unittest
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    CsvException
)


class TestCsvReader(unittest.TestCase):
    def _creer_csv_temp(self, contenu):
        # Cree un fichier CSV temporaire pour les tests
        fd, chemin = tempfile.mkstemp(suffix=".csv")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(contenu)
        return chemin

    def test_csv_valide_trois_articles(self):
        contenu = (
            "id;nom;prix\n"
            "1;Clavier;45.50\n"
            "\n"
            "2;Souris;20\n"
            "3;Ecran;199.99\n"
        )
        chemin = self._creer_csv_temp(contenu)
        try:
            resultat = charger_csv(chemin)
            self.assertEqual(len(resultat), 3)
            self.assertEqual(resultat[0], {"id": "1", "nom": "Clavier", "prix": 45.5})
            self.assertEqual(resultat[1]["nom"], "Souris")
            self.assertEqual(resultat[2]["prix"], 199.99)
        finally:
            os.remove(chemin)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant_12345.csv")

    def test_prix_non_numerique(self):
        contenu = "1;Cahier;abc\n"
        chemin = self._creer_csv_temp(contenu)
        try:
            with self.assertRaises(LigneInvalideException):
                charger_csv(chemin)
        finally:
            os.remove(chemin)

    def test_prix_negatif(self):
        contenu = "1;Stylo;-5.0\n"
        chemin = self._creer_csv_temp(contenu)
        try:
            with self.assertRaises(PrixNegatifException):
                charger_csv(chemin)
        finally:
            os.remove(chemin)


if __name__ == "__main__":
    unittest.main()
