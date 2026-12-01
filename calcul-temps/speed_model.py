import pandas as pd
import numpy as np

def load_csv(path):
    df = pd.read_csv(path,sep=";",header=0,decimal=",",encoding="utf-8")
    df.columns = ["names","depth","vp","vs","vp/vs"]
    df = df[["depth", "vp", "vs"]]
    df["depth"] = df["depth"] + 500
    df = df[df["depth"] > 500]
    return df

def build_velocity(layers, wavetype, dz, nx, ny, nz):
    tops = layers["depth"].to_numpy(float)
    v = layers[wavetype].to_numpy(float)

    z_centers = (np.arange(nz) + 0.5) * dz
    idx = np.clip(np.searchsorted(tops, z_centers, side="right") - 1, 0, None)
    vz = v[idx]
    vel = np.broadcast_to(vz[:,None,None], (nz,nx,ny)).copy()

    return vel

