import numpy as np

# Paramètres de grille
steps = (25, 200, 200) # dz, dx, dy
nx, ny = 200, 200
z_bottom = 15_000 # Profondeur max

# Sources synthétiques
src_syn = np.array([(7_500, 20_000, 22_000)])
stations_syn = np.array(
    [
        [500, 26_865, 23_457],
        [500, 20_149, 18_989],
        [500, 21_828, 18_989]
    ]
)
  