import numpy as np
import csv

#lecture de l'inp1.txt pour reprendre les valeurs de nx,ny,nz
with open('inp1.txt',"r") as fichier:
    lignes = fichier.readlines()
vals_indice_grille=lignes[1].strip().split()
vals_pas_grille=lignes[3].strip().split()
nz = int(vals_indice_grille[0])
nx = int(vals_indice_grille[1])
ny = int(vals_indice_grille[2])

# Lecture du format binaire avec numpy (sachant que les valeurs (float) sont codées
# sur 4 octets)
# Faire attention il peut avoir une erreur avec le count puisque j'ai pris 
# uniquement les valeurs utiles (soit nx*ny*nz) i.e nx*ny*nz*4 octets
# d'après le code fortran (ligne 209 : recl = nx*ny*nz*4)
valeurs_1d = np.fromfile("espace_proba_binaire", dtype=np.float32, count=nx*ny*nz)

#transformation du texte en tableau numpy à 3 entrées
espace_proba=np.zeros((nx,ny,nz))
j=0
for iy in range(ny):
    for ix in range(nx):
        for iz in range(nz):
            espace_proba[ix,iy,iz]=valeurs_1d[j]
            j+=1

maximum=np.max(espace_proba)

#ajout du maximum et des coordonnées des stations dans le fichier resultats du code bash
stations = np.loadtxt("position_station_rd.txt")
with open("resultats.csv", "a", newline="") as f:
    writer = csv.writer(f)
    # une ligne : pmax, x1, y1, z1, x2, y2, z2, ...
    writer.writerow([maximum] + stations.flatten().tolist())