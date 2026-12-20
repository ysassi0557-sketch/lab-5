from datetime import datetime
import uuid


class ReservationException(Exception):
    # Exception de base pour toutes les erreurs liees a la reservation
    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    # Levee quand le nombre de places restantes est insuffisant
    pass


class NombreInvalideException(ReservationException):
    # Levee quand le nombre de places demande est negatif ou nul
    pass


class NomClientInvalideException(ReservationException):
    # Levee quand le nom du client est vide ou ne contient que des espaces
    pass


def enregistrer_log(statut, message):
    # Journalise chaque tentative de reservation (reussie ou echouee)
    date_heure = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("reservations.log", "a", encoding="utf-8") as fichier:
        fichier.write(f"[{date_heure}] [{statut}] {message}\n")


class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.reservations = []
        self.file_attente = []

    def reserver(self, nom_client, nb_places):
        # Verification du nom du client
        if not isinstance(nom_client, str) or not nom_client.strip():
            msg = "Nom du client requis."
            enregistrer_log("ECHEC", f"{self.nom} - {msg}")
            raise NomClientInvalideException(msg)

        # Verification du nombre de places
        if not isinstance(nb_places, int) or nb_places <= 0:
            msg = "Nombre de places invalide."
            enregistrer_log("ECHEC", f"{self.nom} - Client: {nom_client} - {msg}")
            raise NombreInvalideException(msg)

        # Verification de la capacite disponible
        if self.places_reservees + nb_places > self.capacite:
            self.file_attente.append((nom_client.strip(), nb_places))
            msg = "Capacite depassee. Client ajoute a la file d'attente."
            enregistrer_log("ATTENTE", f"{self.nom} - Client: {nom_client} ({nb_places} places) - {msg}")
            raise CapaciteDepasseeException(msg)

        # Creation d'un identifiant client unique et validation
        id_client = str(uuid.uuid4())[:8].upper()
        self.places_reservees += nb_places
        self.reservations.append({
            "id": id_client,
            "client": nom_client.strip(),
            "places": nb_places
        })

        confirmation = f"Reservation confirmee pour {nom_client.strip()} [ID: {id_client}] ({nb_places} places)."
        enregistrer_log("SUCCES", f"{self.nom} - {confirmation}")
        print(confirmation)

    def afficher(self):
        print(f"Evenement : {self.nom} - {self.places_reservees}/{self.capacite} places reservees")
        if self.file_attente:
            print(f"File d'attente : {len(self.file_attente)} demande(s)")


if __name__ == "__main__":
    concert = Evenement("Concert Jazz", 5)

    # Test 1 : nom vide
    try:
        concert.reserver("   ", 2)
    except ReservationException as e:
        print("Erreur :", e)

    # Test 2 : nombre invalide
    try:
        concert.reserver("Youssef", -1)
    except ReservationException as e:
        print("Erreur :", e)

    # Test 3 : reservation valide
    try:
        concert.reserver("Salma", 3)
    except ReservationException as e:
        print("Erreur :", e)

    # Test 4 : capacite depassee
    try:
        concert.reserver("Karim", 4)
    except ReservationException as e:
        print("Erreur :", e)

    concert.afficher()
