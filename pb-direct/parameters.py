import numpy as np

# Paramètres de grille

with open('inp1.txt',"r") as fichier:
    lignes = fichier.readlines()
vals_indice_grille=lignes[1].strip().split()
vals_pas_grille=lignes[3].strip().split()
nz = int(vals_indice_grille[0])
nx = int(vals_indice_grille[1])
ny = int(vals_indice_grille[2])

dz = int(vals_pas_grille[0])
dx = int(vals_pas_grille[1])
dy = int(vals_pas_grille[2])

steps = (dz,dx,dy)

nb_stations = int(lignes[7].strip().split()[0])

# Sources synthétiques
z,x,y = 3_000, 10_000, 12_000
src_syn = np.array([(z+500,x,y)])

stations_syn_man = np.array(
    [
        [500, 26_865, 23_457],
        [500, 20_149, 18_989],
        [500, 21_828, 18_989]
    ]
)

stations_syn_imp = "pos-stations/position_stations_rd.txt" # Pour l'importation de tableaux numpy de localisations de stations importées.
  