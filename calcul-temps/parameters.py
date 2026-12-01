import numpy as np

# Paramètres de grille
steps = (25, 200, 200) # dz, dx, dy
nx, ny = 200, 200
z_bottom = 9_500 # Profondeur max

# Sources synthétiques
z,x,y = 7_500, 20_000, 22_000
src_syn = np.array([(z+500,x,y)])

stations_syn_man = np.array(
    [
        [500, 26_865, 23_457],
        [500, 20_149, 18_989],
        [500, 21_828, 18_989]
    ]
)

stations_syn_imp = "position_station2.txt" # Pour l'importation de tableaux numpy de localisations de stations importées.
  