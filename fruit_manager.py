import json
from typing import Tuple, Union


def ouvrir_inventaire(path: str="data/inventaire.json") -> None:
    """summary"""
    
    with open(path, "r") as f:
        inventaire = json.load(f)
    return inventaire


def ouvrir_tresorerie(path: str="data/tresorerie.txt") -> None:
    """summary"""
    
    with open(path, "r", encoding="utf-8") as f:
        tresorerie = f.read()
        return float(tresorerie)

def ouvrir_prix(path: str="data/prix.json") -> None:
    """summary"""
    
    with open(path, "r", encoding="utf-8") as f:
        prix = json.load(f)
        return prix


def ecrire_inventaire(inventaire: dict, path: str="data/inventaire.json") -> None:
    """summary"""
    
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inventaire, f, ensure_ascii=False, indent=4)


def ecrire_tresorerie(tresorerie: int, path: str="data/tresorerie.txt") -> None:
    """summary"""
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(str(tresorerie))
          

def afficher_inventaire(inventaire: dict) -> None:
    """Afficher l'inventaire de la plantation"""
    
    print("Inventaire actuel de la plantation :")
    for fruit, quantite in inventaire.items():
        print(f"- {fruit.capitalize()} : {quantite} unités")
    print("-"*30)


def afficher_tresorerie(tresorerie: int) -> None:
    print("La tresorerie actuelle :")
    print(f"{round(tresorerie, 2)} euros")
    print("-"*30)


def recolter(inventaire: dict, fruit: str, quantite: int) -> None:
    """Ajouter une quantite à un fruit présent dans l'inventaire"""
    
    try:
        inventaire[fruit.lower()] += quantite
        print(f"Récolté {quantite} {fruit} supplémentaire")
        ecrire_inventaire(inventaire)
        
    except KeyError:
        print(f"Error: les {fruit} ne sont pas présentes dans l'inventaire")
    
    finally:
        print("-"*30)


def vendre(inventaire: dict, fruit: str, quantite: int, tresorerie: str, prix: dict) -> Union[Tuple, None]:
    """soustraire une quantite à un fruit présent dans l'inventaire"""
    try:
        if inventaire[fruit.lower()] >= quantite:
            inventaire[fruit.lower()] -= quantite
            prix_kg = prix.get(fruit, 1)
            tresorerie += prix_kg * quantite
            print(f"Vendu {quantite} {fruit} au prix de {prix_kg} Kg.")
            ecrire_inventaire(inventaire)
            ecrire_tresorerie(tresorerie)
            return inventaire, tresorerie
            
        else:
            print(f"Pas assez de {fruit} pour vendre {quantite} unités.")
            return None
        
    except KeyError:
        print(f"Error: les {fruit} ne sont pas présentes dans l'inventaire")
        return None

    finally:
        print("-"*30)
    

if __name__ == "__main__":
    tresorerie = ouvrir_tresorerie()
    inventaire = ouvrir_inventaire()
    prix = ouvrir_prix()
    
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
    
    recolter(inventaire, "bananes", 10)
    inventaire, tresorerie = vendre(inventaire, "ananas", 5, tresorerie, prix)
    
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
