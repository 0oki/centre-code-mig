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

with open('pb-inverse/resultat_loc','r') as fichier:
    lignes=fichier.readlines()
x0 = int(np.clip(float(lignes[0].strip().split()[0]) // dx, 0, nx - 1))
y0 = int(np.clip(float(lignes[0].strip().split()[1]) // dy, 0, ny - 1))
z0 = int(np.clip(((float(lignes[0].strip().split()[2])) + 500) // dz, 0, nz - 1))

# --- Réglages
DEMI = 3000, 3000, 2000 # x,y,z
SEUIL_3D = 0.5
SEUIL_2D = 0.05
CMAP = "jet"

xlim = (dx*x0 - DEMI[0], dx*x0 + DEMI[0])
ylim = (dy*y0 - DEMI[1], dy*y0 + DEMI[1])
zlim = (dz*z0 - DEMI[2], dz*z0 + DEMI[2])


# Lecture du format binaire avec numpy (sachant que les valeurs (float) sont coder 
# sur 4 octets)
# Faire attention il peut avoir une erreur avec le count puisque j'ai pris 
# uniquement les valeurs utiles (soit nx*ny*nz) i.e nx*ny*nz*4 octets
# d'après le code fortran (ligne 209 : recl = nx*ny*nz*4)
valeurs_1d = np.fromfile("pb-inverse/espace_proba_binaire", dtype=np.float32, count=nx*ny*nz)

#transformation du texte en tableau numpy à 3 entré
espace_proba = valeurs_1d.reshape((nz, nx, ny), order="F").transpose(1, 2, 0)

#normalisation pour avoir une idée de ce que cela représente (pas forcément pertinent)
espace_proba=espace_proba / np.max(espace_proba)

# --- Fonctions de tracé
def nuage_2D(a, b, n1, n2, d1, d2, axis, ax, coupe=False):

    if coupe:
        if axis == 0:
            planAB_proba=espace_proba[x0,:,:]
        elif axis == 1:
            planAB_proba=espace_proba[:,y0,:]
        else:
            planAB_proba=espace_proba[:,:,z0]
    else:
        planAB_proba=np.sum(espace_proba,axis=axis)

    a_idx, b_idx = np.indices((n1, n2))
    A = a_idx * d1
    B = b_idx * d2
    A_flat = A.flatten()
    B_flat = B.flatten()
    proba_planAB_flat = planAB_proba.flatten()
    #masque
    seuil = SEUIL_2D * np.max(proba_planAB_flat)
    masque = proba_planAB_flat > seuil

    A_plot = A_flat[masque]
    B_plot = B_flat[masque]
    proba_planAB_plot = proba_planAB_flat[masque]
    sc=ax.scatter(A_plot, B_plot, c=proba_planAB_plot, cmap="jet", marker="o", alpha=0.8)

    if coupe:
        if axis == 0:
            ax.set_title(r"Coupe $(x_0 Y Z)$")
        elif axis == 1:
            ax.set_title(r"Coupe $(X y_0 Z)$")
        else:
            ax.set_title(r"Coupe $(X Y z_0)$")
    else:
        ax.set_title(fr"Projection sur le plan ${a}{b}$")
    ax.set_xlabel(fr"${a}$ (m)")
    ax.set_ylabel(fr"${b}$ (m)")

    if a == "Z" or b == "Z":
        ax.invert_yaxis()

    if axis == 0:
        ax.set_xlim(*ylim)
        ax.set_ylim(*zlim)
    elif axis == 1:
        ax.set_xlim(*xlim)
        ax.set_ylim(*zlim)
    else:
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)

    return sc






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

# Pour éviter d'avoir trop de points, créer un masque
# Par exemple, on ne garde que les points > 10% de la probabilité maximale
seuil = SEUIL_3D * np.max(proba_espace_flat)
masque = proba_espace_flat > seuil

x_plot = x_flat[masque]
y_plot = y_flat[masque]
z_plot = z_flat[masque]
proba_espace_plot = proba_espace_flat[masque]

# on affiche le nuage de points
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(projection="3d")
sc=ax.scatter(x_plot, y_plot, z_plot, c=proba_espace_plot, cmap="jet", marker="o", alpha=0.8)

ax.set_xlim(*xlim)
ax.set_ylim(*ylim)
ax.set_zlim(*zlim)

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.invert_zaxis() # on inverse l'axe z
ax.set_title("espace des probabilités")
cbar = fig.colorbar(sc, ax=ax, pad=0.15, shrink=0.6)
cbar.set_label("Probabilité associée")

plt.show()





#Trois graphiques de projection de probabilité
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

#figure 1 : plan XY
sc1 = nuage_2D("X","Y", nx, ny, dx, dy, 2, ax1)
fig.colorbar(sc1, ax=ax1, fraction=0.046, pad=0.04)

#figure 2 : plan XZ
sc2 = nuage_2D("X","Z", nx, nz, dx, dz, 1, ax2)
fig.colorbar(sc2, ax=ax2, fraction=0.046, pad=0.04)

#figure 3 : plan YZ
sc3 = nuage_2D("Y","Z", ny, nz, dy, dz, 0, ax3)
fig.colorbar(sc3, ax=ax3, fraction=0.046, pad=0.04)


plt.tight_layout()
plt.show()


#affichage des plans contenant le seisme (selon la simulation)



fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

#figure 1 : plan z0 XY
sc1 = nuage_2D("X","Y",nx,ny,dx,dy,2,ax1,True)
fig.colorbar(sc1, ax=ax1, fraction=0.046, pad=0.04)

#figure 2 : plan y0 XZ
sc2 = nuage_2D("X","Z",nx,nz,dx,dz,1,ax2,True)
fig.colorbar(sc2, ax=ax2, fraction=0.046, pad=0.04)

#figure 3 : plan x0 YZ
sc3 = nuage_2D("Y","Z",ny,nz,dy,dz,0,ax3,True)
fig.colorbar(sc3, ax=ax3, fraction=0.046, pad=0.04)


plt.tight_layout()
plt.show()
