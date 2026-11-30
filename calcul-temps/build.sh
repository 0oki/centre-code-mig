#!/bin/sh
# Compile FTeik3d en module Python "fteik3d".
# Prérequis : gfortran (système) + pip install numpy meson ninja
# Le FFLAGS="-I$PWD" indique à gfortran où trouver le fichier d'include,
# car f2py compile dans un sous-dossier temporaire.
FFLAGS="-I$PWD" python3 -m numpy.f2py -c FTeik3d_2_0.f90 -m fteik3d only: fteik3d_2
