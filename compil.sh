#!/bin/bash

#permet d'aller chercher l'endroit ou est installé gfortran
export PATH="/c/msys64/ucrt64/bin:$PATH" 

echo "=== 1. Génération des données par Python ==="
python tableau_locstation_modelevitesse_tempspointe.py

echo "=== 2. Compilation du code Fortran ==="
gfortran -O3 -I pb-direct -c pb-inverse/locprobaPS.f90  -o pb-inverse/locprobaPS.o
gfortran -O3 -I pb-direct -c pb-inverse/makevel_1.0.f90 -o pb-inverse/makevel_1.0.o
gfortran -O3 -I pb-direct -c pb-direct/FTeik3d_2.0.f90  -o pb-direct/FTeik3d_2.0.o
gfortran -O3 -o pb-inverse/locprobaPS.exe pb-inverse/locprobaPS.o pb-inverse/makevel_1.0.o pb-direct/FTeik3d_2.0.o

echo "=== 3. Exécution du programme Fortran ==="
./pb-inverse/locprobaPS.exe < inp1.txt

echo "=== 4. Affichage des résultats par Python ==="
python pb-inverse/intervals_confiance.py

echo "=== Processus complet terminé avec succès ! ==="
