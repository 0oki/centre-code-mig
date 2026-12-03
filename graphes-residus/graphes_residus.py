import numpy as np
import matplotlib.pyplot as plt

src = np.load("graphes-residus/src.npy")

recepteurs = np.load("graphes-residus/recepteurs.npy")
dist = np.linalg.norm(recepteurs[:,1:] - np.array([src[0][1],src[0][2]]), axis=1)
ordre = np.argsort(dist)
dist = dist[ordre]

tpo, tso = np.load("temps-reception/tpo.npy").T[ordre], np.load("temps-reception/tso.npy").T[ordre]
tpc, tsc = np.load("temps-reception/tpc.npy")[0][ordre], np.load("temps-reception/tsc.npy")[0][ordre]
res_p, res_s = tpo - tpc, tso - tsc


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14,10))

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

plt.tight_layout()
plt.show()

