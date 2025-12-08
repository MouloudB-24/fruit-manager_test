import json


def ouvrir_inventaire(path: str) -> None:
    with open(path, "r") as f:
        inventaire = json.load(f)
    return inventaire


def ecrire_inventaire(inventaire: dict, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inventaire, f, ensure_ascii=False, indent=4)
          

def afficher_inventaire(inventaire: dict) -> None:
    """Afficher l'inventaire de la plantation"""
    
    print("Inventaire actuel de la plantation :")
    for fruit, quantite in inventaire.items():
        print(f"- {fruit.capitalize()} : {quantite} unités")


def recolter(inventaire: dict, fruit: str, quantite: int) -> None:
    """Ajouter une quantite à un fruit présent dans l'inventaire"""
    
    try:
        inventaire[fruit.lower()] += quantite
        print(f"Récolté {quantite} {fruit} supplémentaire")
    except KeyError:
        print(f"Error: les {fruit} ne sont pas présentes dans l'inventaire")


def vendre(inventaire: dict, fruit: str, quantite: int) -> None:
    """soustraire une quantite à un fruit présent dans l'inventaire"""
    try:
        if inventaire[fruit.lower()] >= quantite:
            inventaire[fruit.lower()] -= quantite
            print(f"Vendu {quantite} {fruit}.")
        else:
            print(f"Pas assez de {fruit} pour vendre {quantite} unités.")
    except KeyError:
        print(f"Error: les {fruit} ne sont pas présentes dans l'inventaire")


if __name__ == "__main__":
    afficher_inventaire(inventaire)
    recolter(inventaire, "bananes", 20)
    vendre(inventaire, "bananes", 50)
    afficher_inventaire(inventaire)
          