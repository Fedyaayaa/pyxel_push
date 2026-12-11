import pyxel

def update():
    pass  # steps 1 and 2

def draw():  # step 3
    pyxel.cls(pyxel.COLOR_NAVY)
    pyxel.text(62, 56, "Bonjour !", pyxel.COLOR_WHITE)

state = {
    "grille": [],
    "ligne": 0,
    "colonne": 0,
    "niveau": 1,
    "coups": 0,
    "fin": False
}

def charger_niveau():
    chemin = "niveau" + str(state["niveau"]) + ".txt"
    with open(chemin, "r", encoding="utf-8") as file:
        content = file.read()
    #On remet la grille à 0, pour éviter de combiner plusieurs grilles
    state["grille"] = [] 
    
    for row in content.splitlines():
        state["grille"].append(list(row))
    
    for row in range(len(state["grille"])):
        for col in range(len(state["grille"][row])):
            if state["grille"][row][col] == "@" or state["grille"][row][col] == "+":
                state["ligne"] = row
                state["colonne"] = col
                
    state["coups"] = 0
    
#on lance le jeu
charger_niveau()

pyxel.init(160, 120, title="Pyxel Push")
pyxel.run(update, draw)
