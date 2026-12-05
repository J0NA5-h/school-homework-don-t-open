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
    "gravite" : 0.0025,     #la force de la GRAVITEEEEEEEEE
    "fps" : 600,            # j'ai mis à 600 car sinon ça rend mal (c'est sacadé,ect)
    "tuiles" : {(1, 7)}     # j'ai vu sur YT qu'on devait mettre les tuiles de manière explicite pour les rendre solides
    }