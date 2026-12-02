#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
#permet d'aller cherche l'endroit ou est installé gfortran
export PATH="/c/msys64/ucrt64/bin:$PATH" 


read -r -p "Combien de tirages ? " N    # nombre de tirages en tout != nombre de stations

# Compilation 
gfortran -O3 -I pb-direct -c pb-inverse/locprobaPS.f90  -o pb-inverse/locprobaPS.o
gfortran -O3 -I pb-direct -c pb-inverse/makevel_1.0.f90 -o pb-inverse/makevel_1.0.o
gfortran -O3 -I pb-direct -c pb-direct/FTeik3d_2.0.f90  -o pb-direct/FTeik3d_2.0.o
gfortran -O3 -o pb-inverse/locprobaPS.exe pb-inverse/locprobaPS.o pb-inverse/makevel_1.0.o pb-direct/FTeik3d_2.0.o

# Vide la liste des résultats

for ((i=1; i<=N; i++)) #boucle for pour le nombre de simulations
do
    echo "Tirage $i / $N"
    #génération des stations aléatoires --> retourne un array pour le code de jules
    python "pb-direct/generation_stations.py"
    #génération des temps d'arrivée
    python "pb-direct/calcul-temps.py"
    #Génération de la grille de probabilité
    ./pb-inverse/locprobaPS.exe < inp1.txt
    #Tracé des incertitudes
    python "pb-inverse/intervals_confiance.py"
done

echo "=== Processus complet terminé avec succès ! ==="