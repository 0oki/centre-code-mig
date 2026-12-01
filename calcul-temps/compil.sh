#!/bin/bash

#permet d'aller cherche l'endroit ou est installer gfortrant
export PATH="/c/msys64/ucrt64/bin:$PATH" 

echo "=== 1. Génération des données par Python ==="
python Infos/Networks/tableau_locstation_modelevitesse_tempspointe.py

echo "=== 2. Compilation du code Fortran ==="
gfortran -O3 -c locprobaPS.f90 makevel_1.0.f90 FTeik3d_2.0.f90 
gfortran -O3 -o locprobaPS.exe locprobaPS.o makevel_1.0.o FTeik3d_2.0.o

echo "=== 3. Exécution du programme Fortran ==="
./locprobaPS.exe < inp1.txt

echo "=== 4. Affichage des résultats par Python ==="
python intervals_confiance.py

echo "=== Processus complet terminé avec succès ! ==="
