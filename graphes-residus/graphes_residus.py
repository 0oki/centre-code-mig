import numpy as np
import matplotlib.pyplot as plt

with open("inp1.txt","r") as f:
    lignes = f.readlines()
sigmapi = float(lignes[9].strip().split()[0])
sigmasi = float(lignes[11].strip().split()[0])

src = np.load("graphes-residus/src.npy")

recepteurs = np.load("graphes-residus/recepteurs.npy")
dist = np.linalg.norm(recepteurs[:,1:] - np.array([src[0][1],src[0][2]]), axis=1)
ordre = np.argsort(dist)
dist = dist[ordre]

tpo, tso = np.load("temps-reception/tpo.npy").T[ordre], np.load("temps-reception/tso.npy").T[ordre]
tpc, tsc = np.load("temps-reception/tpc.npy")[0][ordre], np.load("temps-reception/tsc.npy")[0][ordre]
res_p, res_s = tpo - tpc, tso - tsc
idx = np.flatnonzero(res_s < 0.3)

# res_p, res_s = res_p[idx], res_s[idx]
# dist = dist[idx]

res_p_pond = res_p 
res_s_pond = res_s 

res_p_moy = np.mean(res_p_pond)
res_p_std = np.std(res_p_pond, ddof=1)

res_s_moy = np.mean(res_s_pond)
res_s_std = np.std(res_s_pond, ddof=1)

bound_p = np.max(np.abs([res_p.min(), res_p.max(), res_p_moy - res_p_std, res_p_moy + res_p_std])) * 1.4
bound_s = np.max(np.abs([res_s.min(), res_s.max(), res_s_moy - res_s_std, res_s_moy + res_s_std])) * 1.4


fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(13,11))

ax1.plot(dist, res_p, label=r"Résidus sur $t_p$")
ax1.plot(dist, res_s, label=r"Résidus sur $t_s$")
ax1.set_xlabel("Distance de la station à l'épicentre (m)")
ax1.set_ylabel("Résidus (s)")
ax1.set_title("Évaluation des résidus en fonction de la distance des stations à l'épicentre")
ax1.legend()

ax2.scatter(res_s, res_p, label=r"$res_p = f(res_s)$")
ax2.plot([res_s.min(),res_s.max()],[res_s.min(),res_s.max()], "k--", alpha=0.6, lw=0.6)
ax2.set_xlabel(r"Résidus sur les ondes S")
ax2.set_ylabel(r"Résidus sur les ondes P")
ax2.set_title(r"Évaluation de la corrélation des erreurs sur $t_p$ et $t_s$")
ax2.legend()

ax3.hist(res_p_pond, bins=10, color="skyblue", edgecolor="white", alpha=0.7, label=r"Distribution en $res_p$ pondérés")
# Espérance (moyenne)
ax3.axvline(res_p_moy, color="crimson", linestyle="--", linewidth=1, label=f"Espérance (μ = {res_p_moy:.2f})")

# Intervalle [moyenne - écart-type, moyenne + écart-type]
ax3.axvspan(res_p_moy - res_p_std, res_p_moy + res_p_std, color="crimson", alpha=0.07, label=f"±1 écart-type (σ = {res_p_std:.2f})")
ax3.axvline(res_p_moy - res_p_std, color="crimson", linestyle=":", linewidth=1.2)
ax3.axvline(res_p_moy + res_p_std, color="crimson", linestyle=":", linewidth=1.2)

ax3.set_xlim(-bound_p,bound_p)
ax3.set_title(r"Histogramme des résidus sur $t_p$")
ax3.set_xlabel(r"Valeur de $res_p$")
ax3.set_ylabel("Effectif")
ax3.legend()

ax4.hist(res_s_pond, bins=10, color="skyblue", edgecolor="white", alpha=0.7, label=r"Distribution en $res_p$ pondérés")
# Espérance (moyenne)
ax4.axvline(res_s_moy, color="crimson", linestyle="--", linewidth=1, label=f"Espérance (μ = {res_s_moy:.2f})")

# Intervalle [moyenne - écart-type, moyenne + écart-type]
ax4.axvspan(res_s_moy - res_s_std, res_s_moy + res_s_std, color="crimson", alpha=0.07, label=f"±1 écart-type (σ = {res_s_std:.2f})")
ax4.axvline(res_s_moy - res_s_std, color="crimson", linestyle=":", linewidth=1.2)
ax4.axvline(res_s_moy + res_s_std, color="crimson", linestyle=":", linewidth=1.2)

ax4.set_xlim(-bound_s,bound_s)
ax4.set_title(r"Histogramme des résidus sur $t_s$")
ax4.set_xlabel(r"Valeur de $res_s$")
ax4.set_ylabel("Effectif")
ax4.legend()


plt.tight_layout()

plt.savefig("graphes-residus/etude_residus_rth2_diffratio_18s.pdf")
plt.show()

