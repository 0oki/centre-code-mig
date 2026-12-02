import numpy as np
import matplotlib.pyplot as plt

recepteurs = np.load("recepteurs.npy")
tpo, tso = np.load("temps-reception/tpo.npy"), np.load("temps-reception/tso.npy")
tpc, tsc = np.load("temps-reception/tpc.npy"), np.load("temps-reception/tsc.npy")
src = np.load("src.npy")
res_p, res_s = tpo - tpc, tso - tsc

fig, (ax1, ax1) = plt.subplots(1, 2, figsize=(14,12))

ax1.plot()

