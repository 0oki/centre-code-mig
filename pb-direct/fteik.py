"""Interface Python pour FTeik3d_2 (Noble & Gesret, Mines ParisTech)."""
import numpy as np
from scipy.interpolate import RegularGridInterpolator
import fteik3d  # module compilé par build.sh


def compute_traveltimes(vel, src, spacing, nsweep=1, eps=5.0):
    """
    vel     : ndarray (nz-1, nx-1, ny-1), vitesses au CENTRE des cellules
              (m/s si spacing en m  ->  temps en s ; km/s et km marchent aussi)
    src     : (z, x, y) position de la source, même unité que spacing
    spacing : (dz, dx, dy)
    Retourne tt (nz, nx, ny) float32 : temps aux NOEUDS (coins des cellules),
    tt[i, j, k] est le temps au point (i*dz, j*dx, k*dy).
    """
    vel = np.asfortranarray(vel, dtype=np.float32)
    nz, nx, ny = (n + 1 for n in vel.shape)
    dz, dx, dy = spacing
    # Le Fortran fait « stop » en cas d'erreur, ce qui tuerait Python :
    # on vérifie donc les entrées ici, côté Python.
    if min(nz, nx, ny) < 3:
        raise ValueError("Il faut au moins 3 noeuds par axe (vel >= 2 cellules par axe)")
    if vel.min() <= 0:
        raise ValueError("Vitesses <= 0")
    if min(dz, dx, dy) <= 0:
        raise ValueError("Pas de grille <= 0")
    for s, n, d, nom in zip(src, (nz, nx, ny), (dz, dx, dy), "zxy"):
        if not 0 <= s <= (n - 1) * d:
            raise ValueError(f"Source hors modèle selon {nom}: [0, {(n-1)*d}]")
    if eps > min(nz, nx, ny):
        raise ValueError("eps trop grand")
    return fteik3d.fteik3d_2(vel, *src, dz, dx, dy, nsweep, eps)


def interpolator(tt, spacing):
    """Fonction f([[z,x,y], ...]) -> temps (interpolation trilinéaire)."""
    axes = [np.arange(n) * d for n, d in zip(tt.shape, spacing)]
    return RegularGridInterpolator(axes, tt)
