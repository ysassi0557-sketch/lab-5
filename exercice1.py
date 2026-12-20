from datetime import datetime


class TransactionException(Exception):
    # Exception de base pour toutes les erreurs financieres
    def __init__(self, message):
        super().__init__(message)


class SoldeInsuffisantException(TransactionException):
    # Levee lorsque le retrait depasse le solde disponible
    pass


class MontantNegatifException(TransactionException):
    # Levee lorsqu'un depot ou retrait est negatif ou nul
    pass


def logger_erreur(message):
    # Enregistre automatiquement l'erreur avec la date dans un fichier log
    horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("erreurs_banque.log", "a", encoding="utf-8") as fichier:
        fichier.write(f"[{horodatage}] {message}\n")


class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0.0):
        self.titulaire = titulaire
        self.solde = float(solde_initial)

    def deposer(self, montant):
        # Verification du montant avant le depot
        if montant <= 0:
            msg = f"Depot invalide ({montant} EUR) : le montant doit etre positif."
            logger_erreur(msg)
            raise MontantNegatifException(msg)
        self.solde += montant

    def retirer(self, montant):
        # Verification du montant negatif ou nul
        if montant <= 0:
            msg = f"Retrait invalide ({montant} EUR) : le montant doit etre positif."
            logger_erreur(msg)
            raise MontantNegatifException(msg)
        # Verification du solde suffisant
        if montant > self.solde:
            msg = "Solde insuffisant pour ce retrait."
            logger_erreur(f"{self.titulaire} - {msg} (demande: {montant} EUR, solde: {self.solde} EUR)")
            raise SoldeInsuffisantException(msg)
        self.solde -= montant

    def afficher(self):
        print(f"Compte : {self.titulaire} | Solde : {self.solde:.2f} EUR")


if __name__ == "__main__":
    compte = CompteBancaire("Alice", 100)
    compte.afficher()

    # Test 1 : retrait superieur au solde
    try:
        compte.retirer(150)
    except TransactionException as e:
        print("Erreur :", e)

    # Test 2 : depot negatif
    try:
        compte.deposer(-50)
    except MontantNegatifException as e:
        print("Erreur :", e)
