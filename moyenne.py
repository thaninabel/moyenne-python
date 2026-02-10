#!/usr/bin/env python3

def calculer_moyenne(liste_notes):
    if len(liste_notes) == 0:
        return 0
    return sum(liste_notes) / len(liste_notes)

# Exemple d'utilisation
notes = [12, 15, 8, 17, 14]
moyenne = calculer_moyenne(notes)

print(f"Notes : {notes}")
print(f"Moyenne : {moyenne:.2f}/20")
print("✅ Calculatrice moyenne fonctionnelle !")
