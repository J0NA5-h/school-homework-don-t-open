import pyxel


# merci à la chaine inboundshovel pour l'idée de mettre tout en variable pour la lisibilitée.

Acc = {
    "sol" : 0.005,          # accélération au sol
    "air" : 0.0035          # accélération dans les airs
    }

Frott = {
    "appui" : 0.991,        # frottements lorsque la touche pour avancer et appuyée
    "lache" : 0.99,         # frottements lorsque la touche pour avancer n'est pas appuyée
    "air" : 0.987           # frottements dans les airs
    }

Vit = {
    "v_min" : 0.06,         # vitesse du début pour ne pas accéléré car c bizarre sinon
    "v_depart" : 0.03,      # en dessous, on donne le coup de départ ,doit être < VMIN
    "v_arret" : 0.01,       # en dessous, sans touche, on s'arrête net
    "v_saut" : -0.5,        # c'est la vitesse verticale au moment du saut (négatif = vers le haut)
    "v_chutemax" : 0.8      # vitesse de chute maximale
    }

Glb = {
    "gravite" : 0.0025,      #la force de la GRAVITEEEEEEEEE
    "fps" : 600,             # j'ai mis à 600 car sinon ça rend mal (c'est sacadé,ect)
    "tuiles" : {(1, 7)}     # j'ai vu sur YT qu'on devait mettre les tuiles de manière explicite pour les rendre solides
    }




# --- initialisation de pyxel ---
pyxel.init(320, 240, title="les chats de M Barodine", fps = Glb["fps"], display_scale=2)
pyxel.load("game.pyxres")

# position de la caméra
datacam = [0, 0]
# l'indice 0 indique quel perso c'est, le 1er indique son état, vivant ou mort.
# les 2e et 3e indiquent son emplacement, le 4e et 5e indiquent sa vitesse, le 6e indique s il est sur le sol ou non.
# le 7e indique sa taille, le 8e indique si il est présent.

dataperso0 = [0, True, 160, 120, 0, 0, True, 4, True]
dataperso1 = [1, True, 160, 120, 0, 0, True, 0, False]
dataperso2 = [2, True, 0, 0, 0, 0, True, 0, False]
dataperso3 = [3, True, 0, 0, 0, 0, True, 0, False]

persou = 0

perso = (
    dataperso0,
    dataperso1,
    dataperso2,
    dataperso3,
)  # pycharm a mis la liste sur plusieures lignes, et ça rend bien donc on garde



while True:

    p = perso[persou]
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    # btn revois True ou false, donc soit 1, soit 0. ce qui permet de conaitre la direction(merci YT)
    direction = pyxel.btn(pyxel.KEY_RIGHT) - pyxel.btn(pyxel.KEY_LEFT)

    # horizontal
    if p[6]:  # si le perso est au sol
        accel = Acc["sol"]
        if direction != 0:
            frott = Frott["appui"]
        else:
            frott = Frott["lache"]
    else:
        accel = Acc["air"]
        frott = Frott["air"]

    p[4] *= frott
    if direction != 0:
        if p[6] and abs(p[4]) < Vit["v_depart"]:  # abs pour valeure absolue
            # si c'est au sol et si abs(sa vitesse) est inférieur au truc, on lui met un boost(l'accel rend mieu avec)
            p[4] = direction * Vit["v_min"]
        else:
            p[4] += direction * accel
    elif p[6] and abs(p[4]) < Vit["v_arret"]:  # même chose que au-dessus sauf que direction = 0
        p[4] = 0  # on arrête le perso

    # verticale
    if p[6] and (pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_SPACE)):  # si au sol+ touche appuyée. j'ai mis espace au cas où.
        p[5] = Vit["v_saut"]  # p5 est la vitesse verticale
        p[6] = False  # le perso deviens en l'air.

    for i in range(4):
        if perso[i][8]:
            if perso[i][5] >= 0:  # ce serait marant d'essayer de sauter et ne pas pouvoir car t'es au sol
                a = perso[i]
                t = 0
                if a[7] == 1:
                    t = 16 * a[7] / 2

                elif a[7] == 2:
                    t = 12.5 * a[7] / 2

                elif a[7] == 3:
                    t = 10.5 * a[7] / 2

                elif a[7] == 4:
                    t = 10 * a[7] / 2
                tx = int(a[2]) // 8
                ty = int(a[3] + t) // 8
                if pyxel.tilemaps[0].pget(tx, ty) in Glb["tuiles"]:
                    a[3] = ty * 8 - t
                    a[5] = 0
                    a[6] = True
                else:
                    a[6] = False
                    a[5] = min(a[5] + Glb["gravite"], Vit["v_chutemax"])

            else:
                perso[i][6] = False
                perso[i][5] = min(perso[i][5] + Glb["gravite"], Vit["v_chutemax"])


    # position
    p[2] += p[4]
    for i in range(4):
        perso[i][3] += perso[i][5]

    datacam[0] = p[2] - 160
    datacam[1] = p[3] - 120

    # dédoublement:
    if pyxel.btnp(pyxel.KEY_O) and p[7] > 1:
        for i in range(4):
            q = perso[i]  # q = le nouveau
            if q[8] == False:
                q[8] = True
                p[7] -= 1
                q[4] = 0  # ça évite de stocker la vitesse entre les trucs
                q[5] = 0  # en bref, je remet tout à 0 (ce serait marant mais débile si on pouvait stocker la vitesse)
                q[7] += 1
                p[3] += 8  # c car je pense que le perso est généré du coin haut gache, ce qui fait que le perso décole
                q[2] = p[2]
                q[3] = p[3] - 8
                persou = i
                break

    if pyxel.btnp(pyxel.KEY_P):
        for i in range(1, 4):
            if perso[(persou + i) % 4][8]:  # le %4 veut dire modulo 4, dc ça permet de tester tout sans utiliser 4 if
                persou = (persou + i) % 4
                break

    if pyxel.btnp(pyxel.KEY_I):
        p = perso[persou]
        for i in range(4):
            if i != persou:
                q = perso[i]
                if q[8]:
                    if p[2] <= q[2] + 8 * q[7] and p[2] + 8 * p[7] >= q[2] and p[3] <= q[3] + 8 * q[7] and p[3] + 8 * p[7] >= q[3]:
                        if p[7] == 1:
                            p[3] -= 8
                        p[7] += q[7]
                        q[7] = 0
                        q[8] = False

    pyxel.cls(0)
    pyxel.camera(datacam[0], datacam[1])
    pyxel.bltm(datacam[0], datacam[1], 0, datacam[0], datacam[1], 320, 240)
    # mettre scale=var pour changer la taille
    for i in range(4):
        a = perso[i]
        if a[8] == True:
            pyxel.blt(a[2], a[3], 0, 16, 16, 8, 8, 0, 0, a[7])
    pyxel.camera()

    pyxel.flip() # c'était géré par pyxel.run(update, draw) avant