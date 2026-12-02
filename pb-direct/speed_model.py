import pandas as pd
import numpy as np

def shift_depth(path,shift=500, min_depth=500):
    vals = np.loadtxt(path, dtype=float).ravel()
    n = vals.shape[0]
    vals[2::3] += shift
    idx_min = n // 3 - vals[2::3][vals[2::3] > min_depth].shape[0] 
    vals = vals[idx_min*3:]
    np.savetxt(path, vals)


def load_txt(path,):
    """
    Lit model_vitesse.txt : paquets de 3 lignes -> Vp (m/s), Vp/Vs, profondeur du toit (m).

    shift           : décalage vertical du repère de la grille (m)
    already_shifted : True  -> les profondeurs du fichier contiennent déjà le décalage
                      False -> le décalage `shift` est ajouté aux profondeurs lues
    min_depth       : on supprime les couches dont le toit est à une profondeur <= min_depth,
                      APRÈS application du décalage (donc dans le repère de la grille).
                      None -> aucune couche supprimée.

    Retourne un DataFrame (depth, vp, vs) trié par profondeur, compatible avec build_velocity.
    """
    vals = np.loadtxt(path, dtype=float).ravel()
    if vals.size % 3 != 0:
        raise ValueError(f"{path} : {vals.size} valeurs, ce n'est pas un multiple de 3 (Vp, Vp/Vs, profondeur)")
    vp, ratio, depth = vals.reshape(-1, 3).T
    df = pd.DataFrame({"depth": depth, "vp": vp, "vs": vp / ratio})
    return df.sort_values("depth").reset_index(drop=True)

def build_velocity(layers, wavetype, dz, nx, ny, nz):
    depth = layers["depth"].to_numpy(float)
    v = layers[wavetype].to_numpy(float)
    limites = np.floor(depth[:-1] / dz + 0.5).astype(int)      # nint ; dernière profondeur ignorée
    idx = np.searchsorted(limites, np.arange(nz), side="right")  # couche de chaque cellule. Les profondeurs indiquées correspondent au fond de chaque couche !
    vz = v[idx]
    vel = np.broadcast_to(vz[:,None,None], (nz,nx,ny)).copy()

    return vel

