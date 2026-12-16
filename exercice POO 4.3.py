import random

class Carte:
    def __init__(self, puissance, forme):
        self.puissance = puissance
        self.forme = forme

    def __str__(self):
        return f"{self.puissance} de {self.forme}"

class JeuDeCartes:
    formes = ['Cœur', 'Carreau', 'Trèfle', 'Pique']
    puissances = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'Valet', 'Dame', 'Roi', 'As']

    def __init__(self):
        self.cartes = []

    def randomiser_les_cartes(self):
        for forme in JeuDeCartes.formes:
            for puissance in JeuDeCartes.puissances:
                self.cartes.append(Carte(puissance, forme))
        random.shuffle(self.cartes)

    def distribuer_les_cartes(self, joueur1, joueur2):
        self.randomiser_les_cartes()
        for i in range(52):
            if i % 2 == 0:
                joueur1.carte_en_possession.append(self.cartes[i])
            else:
                joueur2.carte_en_possession.append(self.cartes[i])

class Joueur:
    def __init__(self):
        self.carte_en_possession = []

    def choisir_carte(self, jeu):
        print("\nCartes en possession du joueur :")
        for i, carte in enumerate(jeu):
            print(f"{i+1}. {carte}")

        while True:
            try:
                choix = int(input("Choisissez une carte à jouer (entrez le numéro) : ")) - 1
                if 0 <= choix < len(self.carte_en_possession):
                    return self.carte_en_possession.pop(choix)
                else:
                    print("Choix invalide. Veuillez choisir un numéro valide.")
            except ValueError:
                print("Veuillez entrer un nombre.")

class Bataille:
    def lancer_bataille(self, joueur1, joueur2):
        carte_joueur1 = joueur1.choisir_carte(joueur1.carte_en_possession)
        carte_joueur2 = joueur2.choisir_carte(joueur2.carte_en_possession)

        print(f"Joueur 1 joue : {carte_joueur1}")
        print(f"Joueur 2 joue : {carte_joueur2}")

        return carte_joueur1, carte_joueur2

    def donner_resultat(self, carte1, carte2):
        if JeuDeCartes.puissances.index(carte1.puissance) > JeuDeCartes.puissances.index(carte2.puissance):
            print("Joueur 1 gagne le tour!")
            return 'joueur1'
        elif JeuDeCartes.puissances.index(carte1.puissance) < JeuDeCartes.puissances.index(carte2.puissance):
            print("Joueur 2 gagne le tour!")
            return 'joueur2'
        else:
            print("Égalité! Relancez la bataille.")
            return None

def jouer_partie():
    jeu = JeuDeCartes()
    joueur1 = Joueur()
    joueur2 = Joueur()

    jeu.distribuer_les_cartes(joueur1, joueur2)

    bataille = Bataille()
    tour = 0
    while len(joueur1.carte_en_possession) > 0 and len(joueur2.carte_en_possession) > 0:
        print(f"\nTour {tour + 1}")

        carte_joueur1, carte_joueur2 = bataille.lancer_bataille(joueur1, joueur2)
        result = bataille.donner_resultat(carte_joueur1, carte_joueur2)

        if result == 'joueur1':
            joueur1.carte_en_possession.extend([carte_joueur1, carte_joueur2])
        elif result == 'joueur2':
            joueur2.carte_en_possession.extend([carte_joueur1, carte_joueur2])

        tour += 1

    if len(joueur1.carte_en_possession) > 0:
        print("Joueur 1 gagne la partie!")
    else:
        print("Joueur 2 gagne la partie!")

if __name__ == "__main__":
    jouer_partie()

