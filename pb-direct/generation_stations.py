import numpy as np
import random as rd
import matplotlib.pyplot as plt
from parameters import steps, nb_stations,z,x,y

dz, dx, dy = steps

# --- Localisation du séisme
c = z 
a = x
b = y
loc_seisme = np.array([c + 500,a,b])

# --- Conditions sur les positions
l = 1000 #m
r_min = 2 * max(dx, dy)
r_max = r_min + l
z_min, z_max = 500, 1000
n = nb_stations

rng = np.random.default_rng() 

def rand_pos(n):
    
    r = np.sqrt(rng.uniform(r_min**2, r_max**2, n))
    theta = rng.uniform(0,2*np.pi,n)
    z = rng.uniform(z_min,z_max,n)

    return np.column_stack([z, a + r*np.cos(theta), b + r*np.sin(theta)]) # Combine les 1D en colonnes pour un array 2D.

# --- Calcul du tableau de positions
positions_stations = rand_pos(n)
#positions_stations = (positions_stations/steps).astype(int) * steps
np.savetxt("pos-stations/position_stations_rd.txt", positions_stations)

r_st = np.hypot(positions_stations[:, 1] - a, positions_stations[:, 2] - b)
assert np.all((r_st >= r_min) & (r_st <= r_max))

# --- Tracé

# Contours du tore : cercles intérieur/extérieur en z_min et z_max

fig = plt.figure(figsize=(8,8))
ax = fig.add_subplot(111, projection="3d") #Une ligne, une colonne, première case

z_st, x_st, y_st = positions_stations.T # On extrait la liste des composantes par direction pour que matplotlib puisse tracer correctement

t = np.linspace(0, 2 * np.pi, 200)
for r in (r_min, r_max):
    for z in (z_min, z_max):
        ax.plot(a + r * np.cos(t), b + r * np.sin(t), np.full_like(t, z),
                color="tab:blue", lw=0.8, alpha=0.5) # full_like renvoie un tableau rempli de la même valeur z et de la même forme que t
        
# Quelques arêtes verticales pour matérialiser le volume
for th in np.linspace(0, 2 * np.pi, 8, endpoint=False):
    for r in (r_min, r_max):
        ax.plot([a + r * np.cos(th)] * 2, [b + r * np.sin(th)] * 2,
                [z_min, z_max], color="tab:blue", lw=0.5, alpha=0.35)

# Stations
ax.scatter(x_st, y_st, z_st, c="tab:blue", s=50, label="Stations")
for i, (x, y, z) in enumerate(zip(x_st, y_st, z_st), start=1): #Numérote les stations à partir de 1
    ax.text(x, y, z, f" S{i}", fontsize=9) # Pour écrire le nom de la station
    ax.plot([x, a], [y, b], [z, c], "k--", lw=0.6, alpha=0.5) # Tracé de la ligne qui relie la station au séisme. En noir, pointillés.

# Hypocentre + épicentre
ax.scatter(a, b, c, c="red", marker="*", s=250, label="Séisme (hypocentre)")
ax.plot([a, a], [b, b], [z_min, c], "r:", lw=1)
ax.scatter(a, b, z_min, c="red", marker="x", s=60, label="Épicentre (z = 0)")

ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_zlabel("Profondeur z (m)")
ax.invert_zaxis()
ax.set_title("Stations dans un tore autour de l'épicentre")
ax.legend(loc="upper left")


ax.set_box_aspect((2 * r_max, 2 * r_max, c))

plt.tight_layout()
#plt.savefig("stations_tore_3d.png", dpi=150)
plt.show()