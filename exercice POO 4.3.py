import random


class Carte:
    def __init__(self, puissance, forme):
        self.puissance = puissance
        self.forme = forme

    def __str__(self):
        return f"{self.puissance} de {self.forme}"


class JeuDeCartes:
    formes = ['Cœur', 'Carreau', 'Trèfle', 'Pique']
    puissances = [2, 3, 4, 4, 5, 6, 7, 8, 9, 10, 'Valet', 'Dame', 'Roi', 'As']

    def __init__(self):
        self.cartes = []

    def randomiser_les_cartes(self):
        # On repart d'une liste vide pour ne jamais avoir de doublons
        self.cartes = [Carte(puissance, forme)
                       for forme in JeuDeCartes.formes
                       for puissance in JeuDeCartes.puissances]
        random.shuffle(self.cartes)

    def distribuer_les_cartes(self, joueur1, joueur2):
        self.randomiser_les_cartes()
        joueur1.carte_en_possession.extend(self.cartes[0::2])
        joueur2.carte_en_possession.extend(self.cartes[1::2])


class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.carte_en_possession = []  # la main
        self.deck = []                 # les cartes gagnées

    def nombre_de_cartes(self):
        return len(self.carte_en_possession) + len(self.deck)

    def recharger_main(self):
        """Si la main est vide, on récupère les cartes du deck."""
        if not self.carte_en_possession and self.deck:
            random.shuffle(self.deck)
            self.carte_en_possession.extend(self.deck)
            self.deck.clear()  # on vide le deck pour éviter les doublons
            print(f"\n{self.nom} reprend les cartes de son deck.")

    def choisir_carte(self, consigne):
        self.recharger_main()
        print(f"\nMain de {self.nom} (+ {len(self.deck)} carte(s) dans le deck) :")
        for i, carte in enumerate(self.carte_en_possession):
            print(f"{i+1}. {carte}")

        while True:
            try:
                choix = int(input(f"{consigne} (entrez le numéro) : ")) - 1
                if 0 <= choix < len(self.carte_en_possession):
                    return self.carte_en_possession.pop(choix)
                print("Choix invalide. Veuillez choisir un numéro valide.")
            except ValueError:
                print("Veuillez entrer un nombre.")

    def gagner_cartes(self, cartes):
        self.deck.extend(cartes)


class Bataille:
    def __init__(self, joueur1, joueur2):
        self.joueur1 = joueur1
        self.joueur2 = joueur2
        self.pot = []  # mémorise toutes les cartes en jeu pendant le tour

    def poser_carte(self, joueur, consigne, cachee=False):
        carte = joueur.choisir_carte(consigne)
        self.pot.append(carte)
        if cachee:
            print(f"{joueur.nom} pose une carte face cachée.")
        else:
            print(f"{joueur.nom} joue : {carte}")
        return carte

    def determiner_gagnant(self, carte1, carte2):
        force1 = JeuDeCartes.puissances.index(carte1.puissance)
        force2 = JeuDeCartes.puissances.index(carte2.puissance)
        if force1 > force2:
            return self.joueur1
        if force2 > force1:
            return self.joueur2
        return None  # égalité

    def donner_le_pot(self, gagnant):
        print(f"{gagnant.nom} remporte {len(self.pot)} cartes !")
        gagnant.gagner_cartes(self.pot)
        self.pot.clear()

    def jouer_tour(self):
        carte1 = self.poser_carte(self.joueur1, "Choisissez une carte à jouer")
        carte2 = self.poser_carte(self.joueur2, "Choisissez une carte à jouer")
        gagnant = self.determiner_gagnant(carte1, carte2)

        # Tant qu'il y a égalité, les cartes restent dans le pot
        while gagnant is None:
            print(f"\nÉgalité, BATAILLE ! {len(self.pot)} cartes sont en jeu.")
            reste1 = self.joueur1.nombre_de_cartes()
            reste2 = self.joueur2.nombre_de_cartes()

            # Un joueur sans carte ne peut pas continuer : il perd
            if reste1 == 0 or reste2 == 0:
                if reste1 > 0:
                    self.donner_le_pot(self.joueur1)
                elif reste2 > 0:
                    self.donner_le_pot(self.joueur2)
                return

            cartes_visibles = []
            for joueur in (self.joueur1, self.joueur2):
                # S'il ne reste qu'une carte, elle sert directement de carte visible
                if joueur.nombre_de_cartes() >= 2:
                    self.poser_carte(joueur, "Carte face cachée (ne compte pas)", cachee=True)
                cartes_visibles.append(
                    self.poser_carte(joueur, "Carte qui compte"))

            gagnant = self.determiner_gagnant(*cartes_visibles)

        self.donner_le_pot(gagnant)


def jouer_partie():
    jeu = JeuDeCartes()
    joueur1 = Joueur("Joueur 1")
    joueur2 = Joueur("Joueur 2")
    jeu.distribuer_les_cartes(joueur1, joueur2)

    bataille = Bataille(joueur1, joueur2)
    tour = 0
    while joueur1.nombre_de_cartes() > 0 and joueur2.nombre_de_cartes() > 0:
        tour += 1
        print(f"\n===== Tour {tour} =====")
        bataille.jouer_tour()
        print(f"Score : {joueur1.nom} = {joueur1.nombre_de_cartes()} cartes, "
              f"{joueur2.nom} = {joueur2.nombre_de_cartes()} cartes")

    if joueur1.nombre_de_cartes() > 0:
        print(f"\n{joueur1.nom} gagne la partie !")
    elif joueur2.nombre_de_cartes() > 0:
        print(f"\n{joueur2.nom} gagne la partie !")
    else:
        print("\nMatch nul : plus personne n'a de cartes !")


if __name__ == "__main__":
    jouer_partie()
