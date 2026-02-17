import random

def jeu_de_devinette():
    # 1. Préparation du jeu
    nombre_secret = random.randint(1, 100)
    tentatives = 0
    gagne = False

    print("--- Bienvenue au jeu du Nombre Secret ! ---")
    print("Je pense à un nombre entre 1 et 100.")

    # 2. La boucle de jeu
    while not gagne:
        essai = input("Propose un nombre : ")
        
        # Vérification si l'entrée est bien un chiffre
        if not essai.isdigit():
            print("Oups ! Entre un nombre valide.")
            continue
        
        essai = int(essai)
        tentatives += 1

        # 3. La logique de comparaison
        if essai < nombre_secret:
            print("C'est plus grand ! ⬆️")
        elif essai > nombre_secret:
            print("C'est plus petit ! ⬇️")
        else:
            print(f"Bravo ! Tu as trouvé en {tentatives} coups. 🎉")
            gagne = True

# Lancer le jeu
jeu_de_devinette()