# 🐠 Equilyfish

> **« Equilyfish, l’outil qui plonge dans vos idées pour créer des personnages équilibrés et vivants. »**

---

## 🎯 Concept

**Equilyfish** est un programme de **gestion et de création de fiches de personnages** pour les jeux de rôle.  
Il allie **équilibre** et **fluidité**, permettant aux joueurs comme aux maîtres du jeu de **naviguer entre imagination et structure**.  
Chaque fiche naît d’un tirage intuitif, modulé selon le **niveau d’expérience du joueur**, pour garantir un parfait **équilibre entre hasard et maîtrise**.

---

## 🎨 Direction artistique (DA)

### Identité visuelle

- **Logo :**  
  Un **poisson stylisé** ou **symbole fluide** formé à partir d’un **équilibre de cercles ou de formes géométriques** (inspiré du signe de l’infini ou du yin-yang).  
  La queue du poisson évoque le mouvement, la fluidité et la création.

- **Couleurs dominantes :**  
  - 🩵 Bleu turquoise → créativité, imagination  
  - 🧠 Violet doux → réflexion, équilibre mental  
  - ⚪ Blanc nacré → clarté et structure  

- **Typographie :**  
  - Police principale : sans-serif fluide et arrondie (*Poppins*, *Nunito* ou *Rubik*)  
  - Accent sur la légèreté et la lecture intuitive  

- **Ambiance :**  
  Interface légère, bulles, effets d’ondulation et transitions douces — à l’image d’un monde sous-marin où les idées flottent et prennent forme.

---

## ⚙️ Prototype 1 — Générateur de Fiche (CLI)

Voici la première ébauche fonctionnelle en **Python**, utilisant `numpy` pour les tirages aléatoires.

```python
import numpy as np

def aléatoire(liste) -> int:
    """Retourne un élément aléatoire d'une liste, ou None si elle est vide."""
    if len(liste) == 0:
        return None
    return np.random.choice(liste)

def dices(typedice, nbrdice) -> list[int]:
    """Simule un ou plusieurs lancers de dés selon le type de dé choisi."""
    listdice = [
        [1,2,3,4,5,6],                         # d6
        [1,2,3,4,5,6,7,8],                     # d8
        [1,2,3,4,5,6,7,8,9,10,11,12],          # d12
        [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] # d20
    ]
    return [aléatoire(listdice[typedice]) for _ in range(nbrdice)]

def rollfiche() -> list:
    """Crée une fiche de personnage selon le niveau d’expérience du joueur."""
    print("Bienvenue ^^. Nous allons créer votre fiche de personnage ensemble.")
    TypeJoueurs = int(input("Êtes-vous expérimenté en JDR ? (niv0: premier JDR, niv1: 1-3 JDR, niv2: +3 JDR) : "))
    print("Bien ! Pour débuter votre fiche, il vous faut tirer vos caractéristiques :")

    Stats = [0, 0, 0, 0, 0]

    if TypeJoueurs == 0:
        typeStats = ["Force", "Intellect", "Agilité", "Magie", "Standard"]
        for i in range(5):
            stats = dices(0, 3)
            print(f"\nTrois chiffres ont été tirés aléatoirement pour {typeStats[i]} : {stats}")
            while True:
                try:
                    choix = int(input(f"Choisissez votre valeur de {typeStats[i]} (1, 2 ou 3) : "))
                    if 1 <= choix <= 3:
                        break
                    else:
                        print("⚠️ Merci d’entrer un nombre entre 1 et 3.")
                except ValueError:
                    print("⚠️ Entrée invalide. Veuillez saisir un chiffre (1, 2 ou 3).")
            Stats[i] = stats[choix - 1]
    else:
        for i in range(5):
            Stats[i] = np.sum(dices(0, 3))  # Exemple d’évolution pour joueurs avancés

    print(f"\nVos statistiques finales : {Stats} (aventurier de niveau {TypeJoueurs})")
    return Stats

# Lancement du prototype
rollfiche()
