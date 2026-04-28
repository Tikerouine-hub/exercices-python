menu = {
    "Entrées": [
        {"nom": "Salade César", "prix": 8, "dispo": True},
        {"nom": "Soupe du jour", "prix": 6, "dispo": False},
    ],
    "Plats": [
        {"nom": "Steak frites", "prix": 15, "dispo": True},
        {"nom": "Poisson grillé", "prix": 14, "dispo": True},
        {"nom": "Plat du chef", "prix": 18, "dispo": False},
    ],
    "Desserts": [
        {"nom": "Tiramisu", "prix": 7, "dispo": True},
        {"nom": "Glace", "prix": 5, "dispo": True},
        {"nom": "Dessert mystère", "prix": 9, "dispo": False},
    ]
}


for categorie, plats in menu.items():

    print("\n" + categorie.upper())

    for plat in plats:

      
        if plat["dispo"]:

            nom = plat["nom"].lower()
            prix = f"{plat['prix']}€"

            print(f"- {nom} : {prix}")
menu["Plats"] = menu["Plats"] + [
    {"nom": "Burger", "prix": 12, "dispo": True}
]#ajout d'un plat
menu["Plats"][0]["dispo"] = False#suppresion logique d'un plat et cest une la changement du disponiblité (on peut utilser la méthode dynamique del pour la suppression)
menu["Boissons"] = [
    {"nom": "Coca", "prix": 3, "dispo": True}
]#ajout d'une catégorie
menu["Desserts"]["actif"] = False#suprression logique d'une catégorie