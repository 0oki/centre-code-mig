#!/bin/sh
# Compile FTeik3d en module Python "fteik3d".
# Prérequis : gfortran (système) + pip install numpy meson ninja
# Le FFLAGS="-I$PWD" indique à gfortran où trouver le fichier d'include,
# car f2py compile dans un sous-dossier temporaire.
HERE="$PWD"
SRC="$HERE/pb-direct"                     # contient FTeik3d_2.0.f90 et Include_FTeik3d_2.0.f
TMP=$(mktemp -d /tmp/fteik_build.XXXXXX)
cp "$SRC"/FTeik3d_2.0.f90 "$SRC"/Include_FTeik3d_2.0.f "$TMP"/
cd "$TMP" || exit 1
FFLAGS="-I$TMP" python3 -m numpy.f2py -c FTeik3d_2.0.f90 -m fteik3d only: fteik3d_2 || exit 1
cp fteik3d*.so "$HERE"/
cd "$HERE" && rm -rf "$TMP"
echo "Module copié dans $HERE"