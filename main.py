import numpy as np

def aléatoire(liste) -> int:
    if len(liste) == 0:
        return None;
    return np.random.choice(liste);

def dices(typedice, nbrdice) -> list[int]:
    listdice = [
        [1,2,3,4,5,6], # dicesix
        [1,2,3,4,5,6,7,8], # diceseight
        [1,2,3,4,5,6,7,8,9,10,11,12], # dicetwelve
        [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] # dicetwenty
    ];
    return [aléatoire(listdice[typedice]) for _ in range(nbrdice)];

# TODO: Mettre en place le mode spé niv0 mieux / Autoriser des input char ex niv1
def rollfiche() -> list:
    print("Bienvenue ^^. Ont va créer votre fiche de personnage ensemble.")
    TypeJoueurs = int(input(f"Ete vous expérimenter en JDR (niv0: mon premier JDR, niv1: ~1-3 JDR, niv2: +3 JDR) :"))
    print("Bien pour débuter votre fiche il vous faux tiré vos caractéristiques");
    Stats = [0,0,0,0,0];
    if TypeJoueurs == 0:
        typeStats = ["Force", "Intelect", "Agilite", "Magie", "Standard"]
        for i in range(5):
            stats = dices(0,3);
            print(f"Bien c'est trois chiffres ({stats[0]}, {stats[1]}, {stats[2]}) ont été tirer aléatoirement")
            while True:
                try:
                    EpreuveResolver = int(input(f"Jouer à ce petit jeu pour tirer votre stat de {typeStats[i]} parmi les trois pré-tirées (1, 2 ou 3) : "))
                    if 1 <= EpreuveResolver <= 3:
                        break
                    else:
                        print("⚠️ Merci d’entrer un nombre entre 1 et 3.")
                except ValueError:
                    print("⚠️ Entrée invalide. Veuillez saisir un chiffre (1, 2 ou 3).")
            Stats[i] = stats[EpreuveResolver-1]
    else:
        for i in range(5):
            Stats = dices(0,5);
    print(f"Vos stats sont : {Stats} (aventurier de niv{TypeJoueurs})");

rollfiche()