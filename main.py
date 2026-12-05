import pyxel
from variables_NSI import *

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


def remise_0():
    for i in range(1, 4):
        d = perso[(persou + i) % 4]
        d[2] = 0
        d[3] = 0
        d[4] = 0
        d[5] = 0
        d[6] = True
        d[7] = 0
        d[8] = False
        p[7] = 4
        p[3] -= 8


def bords(a):
    #renvoie (gauche, droite, haut, bas) de la hitbox du perso a.
    #pyxel agrandit le sprite autour de son centre (x+4, y+4),
    #donc la moitié de la taille vaut 4 * taille
    demi = 4 * a[7]
    return a[2] + 4 - demi, a[2] + 4 + demi, a[3] + 4 - demi, a[3] + 4 + demi


def ligne_solide_gra(gauche, droite, y):
    ty = int(y // 8)  #int enlève le .0
    # -(-droite // 8) arrondit vers le haut (ya pas de symbole pour ça :( none )
    for tx in range(int(gauche // 8), int(-(-droite // 8))):
        if pyxel.tilemaps[0].pget(tx, ty) in Glb["tuiles"]:
            return True
    return False

def ligne_solide_murs(haut, bas, x):
    tx =int(x // 8)
    for ty in range(int(haut // 8), int(-(-bas // 8))):
        if pyxel.tilemaps[0].pget(tx,ty) in Glb["tuiles"]:
            return True
    return False


def bouger_vertical(a):
    #gravité + déplacement vertical + collision avec le sol pour le perso a
    a[5] = min(a[5] + Glb["gravite"], Vit["v_chutemax"])
    a[3] += a[5]
    a[6] = False

    if a[5] >= 0:  # on descend : on teste les pieds
        gauche, droite, haut, bas = bords(a)
        if ligne_solide_gra(gauche, droite, bas):
            ty = int(bas // 8)
            a[3] = ty * 8 - (4 + 4 * a[7])  # pieds posés sur le dessus de la tuile
            a[5] = 0
            a[6] = True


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

    # saut
    if p[6] and (pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_SPACE)):  # si au sol+ touche appuyée. j'ai mis espace au cas où.
        p[5] = Vit["v_saut"]  # p5 est la vitesse verticale
        p[6] = False  # le perso deviens en l'air.

    # position horizontale
    pg, pd, ph, pb = bords(p)
    if p[4] < 0:
        if ligne_solide_murs(ph, pb, pg):
            p[4] = 0
    if p[4] > 0:
        if ligne_solide_murs(ph, pb, pd):
            p[4] = 0
    p[2] += p[4]

    # vertical (gravité + collisions) pour tous les persos présents
    for a in perso:
        if a[8]:
            bouger_vertical(a)

    datacam[0] = p[2] - 160
    datacam[1] = p[3] - 120

    # dédoublement:
    if pyxel.btnp(pyxel.KEY_O) and p[7] > 1:
        for i in range(4):
            q = perso[i]  # q = le nouveau
            if q[8] == False:
                q[8] = True
                p[7] -= 1
                p[3] += 4  # le perso rétrécit autour de son centre : on descend de 4 pour garder les pieds au même endroit
                q[4] = 0  # ça évite de stocker la vitesse entre les trucs
                q[5] = 0  # en bref, je remet tout à 0 (ce serait marant mais débile si on pouvait stocker la vitesse)
                q[7] = 1
                q[2] = p[2]
                q[3] = (p[3] + 4 - 4 * p[7]) - 8  # le nouveau est posé juste au-dessus de la tête de p
                persou = i
                break

    if pyxel.btnp(pyxel.KEY_P):
        for i in range(1, 4):
            if perso[(persou + i) % 4][8]:  # le %4 veut dire modulo 4, dc ça permet de tester tout sans utiliser 4 if
                persou = (persou + i) % 4
                break

    # fusion
    if pyxel.btnp(pyxel.KEY_I):
        p = perso[persou]
        for i in range(4):
            if i != persou:
                q = perso[i]
                if q[8]:
                    pg, pd, ph, pb = bords(p)
                    qg, qd, qh, qb = bords(q)
                    if pg <= qd and pd >= qg and ph <= qb and pb >= qh:
                        p[3] -= 4 * q[7]  # le perso grossit autour de son centre : on monte pour garder les pieds au même endroit
                        p[7] += q[7]
                        q[7] = 0
                        q[8] = False

    if pyxel.btnp(pyxel.KEY_T):
        pg, pd, ph, pb = bords(p)
        dejavu_ou_fait = False
        for tx in range(int(pg // 8), int(-(-pd // 8))):
            for ty in range(int(ph // 8), int(-(-pb // 8))):
                if not dejavu_ou_fait and pyxel.tilemaps[0].pget(tx, ty) in Glb["teleporteur"]:
                    dejavu_ou_fait = True
                    if tx < 25:  # téléporteur de gauche
                        remise_0()
                        p[2] = 240
                    else:  # téléporteur de droite
                        remise_0()
                        p[2] = 144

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
    # l'indice 0 indique quel perso c'est, le 1er indique son état, vivant ou mort.
    # les 2e et 3e indiquent son emplacement, le 4e et 5e indiquent sa vitesse, le 6e indique s il est sur le sol ou non.
    # le 7e indique sa taille, le 8e indique si il est présent.