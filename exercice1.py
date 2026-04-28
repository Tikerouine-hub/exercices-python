LARGEUR_MAX = 100

data = {
    "p1": {"texte": "Le code propre facilite la maintenance", "bloc": 1, "ordre": 1, "actif": True},
    "p2": {"texte": "Tester souvent évite beaucoup d erreurs", "bloc": 2, "ordre": 1, "actif": True},
    "p3": {"texte": "Cette phrase ne doit pas s afficher", "bloc": 2, "ordre": 2, "actif": False},
    "p4": {"texte": "Un bon code doit rester simple et clair", "bloc": 3, "ordre": 1, "actif": False},
    "p5": {"texte": "La simplicité améliore la qualité du code", "bloc": 3, "ordre": 2, "actif": True},
    "p6": {"texte": "Refactoriser améliore la compréhension", "bloc": 3, "ordre": 3, "actif": True}
}

def afficher_bloc(lignes: list[str]):
    largeur = min(max(len(l) for l in lignes), LARGEUR_MAX)

    print("-" * (largeur + 4))
    for l in lignes:
        print(f"| {l.ljust(largeur)} |")
    print("-" * (largeur + 4))
    print()

phrases = sorted(
    [p for p in data.values() if p["actif"]],
    key=lambda x: (x["bloc"], x["ordre"])
)

bloc_courant = None
lignes = []

for p in phrases:

    if bloc_courant != p["bloc"]:

        if lignes:
            afficher_bloc(lignes)

        lignes = []
        bloc_courant = p["bloc"]

    lignes.append(p["texte"].lower())

if lignes:
    afficher_bloc(lignes)
data["p2"]["actif"] = False #désactivation d'une phrase,on peut aussi utliser le même logique pour une supprimer loqique d'une phrases(la vrai suppression c'est avec del)
data["p3"]["actif"] = True #activation d'une phrase
data["p5"]["ordre"] = 0 #changement order d'un blocs
data["p1"]["bloc"] = 3#changement d'un blocs 
data["p7"] = {
    "texte": "nouvelle phrase test",
    "bloc": 1,
    "ordre": 2,
    "actif": True
} #ajout d'une phrase
data["p1"]["texte"] = "nouvelle phrase test modifiée"#c'est pour modifier des phrases dans un dictionnaires 
