# test.py - Projet R.K. Photo Pro
def hyperfocale(focale, ouverture, c=0.03):
    """Calcule la distance hyperfocale en mm."""
    return focale * focale / (ouverture * c) + focale

print("Hyperfocale :", round(hyperfocale(50, 2.8) / 1000, 1), "m")


def message():
    print("Bienvenue dans la boîte à outils R.K. Photo Pro !")

message()