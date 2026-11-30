import pandas as pd
import numpy as np

def load_csv(path):
    df = pd.read_csv(path,sep=";",header=0,skiprows=[1,2],decimal=",",encoding="utf-8")
    df.columns = ["names","depth","vp","vs","vp/vs"]
    df = df[["depth", "vp", "vs"]]
    return df

def build_velocity(layers, wavetype, z_bottom, dz, nx, ny):
    tops = layers["depth"].to_numpy(float)
    v = layers[wavetype].to_numpy(float)
    z_top = tops[0]
    nz = int ((z_bottom-z_top)/dz)

    z_centers = z_top + (np.arange(nz) + 0.5) * dz
    idx = np.searchsorted(tops,z_centers,side="right") - 1
    vz = v[idx]
    vel = np.broadcast_to(vz[:,None,None], (nz,nx,ny)).copy()

    return vel

