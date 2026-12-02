import numpy as np
import matplotlib.pyplot as plt

#lecture de l'inp1.txt pour reprendre les valeurs de nx,ny,nz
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


# Lecture du format binaire avec numpy (sachant que les valeurs (float) sont coder 
# sur 4 octets)
# Faire attention il peut avoir une erreur avec le count puisque j'ai pris 
# uniquement les valeurs utiles (soit nx*ny*nz) i.e nx*ny*nz*4 octets
# d'après le code fortran (ligne 209 : recl = nx*ny*nz*4)
valeurs_1d = np.fromfile("pb-inverse/espace_proba_binaire", dtype=np.float32, count=nx*ny*nz)

#transformation du texte en tableau numpy à 3 entré
espace_proba=np.zeros((nx,ny,nz))
j=0
for iy in range(ny):
    for ix in range(nx):
        for iz in range(nz):
            espace_proba[ix,iy,iz]=valeurs_1d[j]
            j+=1

#noramisation pour avoir une idée de ce que cela représente (pas forcément pertinent)
espace_proba=espace_proba / np.max(espace_proba)








#affichage espace des probabilités
#construction de la grille avec le pas d'espace
x_idx, y_idx, z_idx = np.indices((nx, ny, nz))
Z = z_idx * dz
X = x_idx * dx
Y = y_idx * dy

# aplatir les tableaux pour les passer au nuage de points
x_flat = X.flatten()
y_flat = Y.flatten()
z_flat = Z.flatten()
proba_espace_flat = espace_proba.flatten()

# Pour éviter d'avoir trop de point créer un masque
# Par exemple, on ne garde que les points > 10% de la probabilité maximale
seuil = 0.7 * np.max(proba_espace_flat)
masque = proba_espace_flat > seuil

x_plot = x_flat[masque]
y_plot = y_flat[masque]
z_plot = z_flat[masque]
proba_espace_plot = proba_espace_flat[masque]

# on affiche le nuages de points
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(projection="3d")
sc=ax.scatter(x_plot, y_plot, z_plot, c=proba_espace_plot, cmap="jet", marker="o", alpha=0.8)

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.invert_zaxis() # on inverse l'axe z
ax.set_title("espace des probabilités")
cbar = fig.colorbar(sc, ax=ax, pad=0.15, shrink=0.6)
cbar.set_label("Probabilité associée")

plt.show()











#Trois graphique de projection de probabilité
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

#figure 1 : plan XY
planXY_proba=np.sum(espace_proba,axis=2)
x1_idx, y1_idx = np.indices((nx, ny))
X1 = x1_idx * dx
Y1 = y1_idx * dy
x1_flat = X1.flatten()
y1_flat = Y1.flatten()
proba_planXY_flat = planXY_proba.flatten()
#masque
seuil1 = 0.1 * np.max(proba_planXY_flat)
masque1 = proba_planXY_flat > seuil1

x1_plot = x1_flat[masque1]
y1_plot = y1_flat[masque1]
proba_planXY_plot = proba_planXY_flat[masque1]
sc1=ax1.scatter(x1_plot, y1_plot, c=proba_planXY_plot, cmap="jet", marker="o", alpha=0.8)
ax1.set_title("projection sur le plan XY")
ax1.set_xlabel("X (m)")
ax1.set_ylabel("Y (m)")
fig.colorbar(sc1, ax=ax1, fraction=0.046, pad=0.04)

#figure 2 : plan XZ
planXZ_proba=np.sum(espace_proba,axis=1)
x2_idx, z2_idx = np.indices((nx, nz))
X2 = x2_idx * dx
Z2 = z2_idx * dy
x2_flat = X2.flatten()
z2_flat = Z2.flatten()
proba_planXZ_flat = planXZ_proba.flatten()

#masque
seuil2 = 0.05 * np.max(proba_planXY_flat)
masque2 = proba_planXZ_flat > seuil2

x2_plot = x2_flat[masque2]
z2_plot = z2_flat[masque2]
proba_planXZ_plot = proba_planXZ_flat[masque2]
sc2=ax2.scatter(x2_plot, z2_plot, c=proba_planXZ_plot, cmap="jet", marker="o", alpha=0.8)
ax2.set_title("projection sur le plan XZ")
ax2.set_xlabel("X (m)")
ax2.set_ylabel("Z (m)")
ax2.invert_yaxis()
fig.colorbar(sc2, ax=ax2, fraction=0.046, pad=0.04)

#figure 3 : plan YZ
planYZ_proba=np.sum(espace_proba,axis=0)
y3_idx, z3_idx = np.indices((ny, nz))
Y3 = y3_idx * dx
Z3 = z3_idx * dy
y3_flat = Y3.flatten()
z3_flat = Z3.flatten()
proba_planYZ_flat = planYZ_proba.flatten()

#masque
seuil3 = 0.05 * np.max(proba_planYZ_flat)
masque3 = proba_planYZ_flat > seuil3

y3_plot = y3_flat[masque3]
z3_plot = z3_flat[masque3]
proba_planYZ_plot = proba_planYZ_flat[masque3]
sc3=ax3.scatter(y3_plot, z3_plot, c=proba_planYZ_plot, cmap="jet", marker="o", alpha=0.8)
ax3.set_title("projection sur le plan YZ")
ax3.set_xlabel("Y (m)")
ax3.set_ylabel("Z (m)")
ax3.invert_yaxis()
fig.colorbar(sc3, ax=ax3, fraction=0.046, pad=0.04)


plt.tight_layout()
plt.show()


#affichage des plans contenant le seisme (selon la simulation)
#on récupère les coordonées du seisme:
with open('pb-inverse/resultat_loc','r') as fichier:
    lignes=fichier.readlines()
x0=int(float(lignes[0].strip().split()[0])//dx)
y0=int(float(lignes[0].strip().split()[1])//dy)
z0=int(float(lignes[0].strip().split()[2])//dz)


fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

#figure 1 : plan z0 XY
planz0XY=espace_proba[:,:,z0]
x1_idx, y1_idx = np.indices((nx, ny))
X1 = x1_idx * dx
Y1 = y1_idx * dy
x1_flat = X1.flatten()
y1_flat = Y1.flatten()
planz0XY_flat = planz0XY.flatten()
#masque
seuil1 = 0.05 * np.max(planz0XY_flat)
masque1 = planz0XY_flat > seuil1

x1_plot = x1_flat[masque1]
y1_plot = y1_flat[masque1]
planz0XY_plot = planz0XY_flat[masque1]
sc1=ax1.scatter(x1_plot, y1_plot, c=planz0XY_plot, cmap="jet", marker="o", alpha=0.8)
ax1.set_title("probabilité sur plan XY passant z0 seisme")
ax1.set_xlabel("X (m)")
ax1.set_ylabel("Y (m)")
fig.colorbar(sc1, ax=ax1, fraction=0.046, pad=0.04)

#figure 2 : plan y0 XZ
plany0XZ=espace_proba[:,y0,:]
x2_idx, z2_idx = np.indices((nx, nz))
X2 = x2_idx * dx
Z2 = z2_idx * dy
x2_flat = X2.flatten()
z2_flat = Z2.flatten()
plany0XZ_flat = plany0XZ.flatten()

#masque
seuil2 = 0.05 * np.max(plany0XZ_flat)
masque2 = plany0XZ_flat > seuil2

x2_plot = x2_flat[masque2]
z2_plot = z2_flat[masque2]
plany0XZ = plany0XZ_flat[masque2]
sc2=ax2.scatter(x2_plot, z2_plot, c=plany0XZ, cmap="jet", marker="o", alpha=0.8)
ax2.set_title("probabilité sur plan XZ passant y0 seisme")
ax2.set_xlabel("X (m)")
ax2.set_ylabel("Z (m)")
ax2.invert_yaxis()
fig.colorbar(sc2, ax=ax2, fraction=0.046, pad=0.04)

#figure 3 : plan x0 YZ
planx0YZ=espace_proba[x0,:,:]
y3_idx, z3_idx = np.indices((ny, nz))
Y3 = y3_idx * dx
Z3 = z3_idx * dy
y3_flat = Y3.flatten()
z3_flat = Z3.flatten()
planx0YZ_flat = planx0YZ.flatten()

#masque
seuil3 = 0.05 * np.max(planx0YZ_flat)
masque3 = planx0YZ_flat > seuil3

y3_plot = y3_flat[masque3]
z3_plot = z3_flat[masque3]
planx0YZ_plot = planx0YZ_flat[masque3]
sc3=ax3.scatter(y3_plot, z3_plot, c=planx0YZ_plot, cmap="jet", marker="o", alpha=0.8)
ax3.set_title("probabilité sur plan YZ passant x0 seisme")
ax3.set_xlabel("Y (m)")
ax3.set_ylabel("Z (m)")
ax3.invert_yaxis()
fig.colorbar(sc3, ax=ax3, fraction=0.046, pad=0.04)


plt.tight_layout()
plt.show()



#probabilité 1D 