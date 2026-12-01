#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
#permet d'aller cherche l'endroit ou est installer gfortrant
export PATH="/c/msys64/ucrt64/bin:$PATH" 


read -r -p "Combien de tirages ? " N    # nombre de tirages en tout != nombre de stations

# Compilation (une seule fois)
gfortran -O3 -c locprobaPS.f90 makevel_1.0.f90 FTeik3d_2.0.f90 
gfortran -O3 -o locprobaPS.exe locprobaPS.o makevel_1.0.o FTeik3d_2.0.o
# Vide la liste des résultats

for ((i=1; i<=N; i++)) #boucle for pour le nombre de simulations
do
    echo "Tirage $i / $N"
    # Supprime les fichiers du tirage précédent
    rm -f stations.npy
    #generation des stations aleatoires --> retourne un array pour le code de jules
    python generation_stations.py
    #generation des temps d'arrivée
    #code jules qui retourne un fichier texte avec les temps et un fichier texte avec le modèle de vitesse
    python calcul-temps.py
    #Génération de la grille de probabilité
    ./locprobaPS.exe < inp1.txt
    #Détermination du maximum de probabilité et ajout dans le fichier liste_pmax -> retourne la variable maximum qui correspond au max de proba en question
    python determination_max.py
done

echo "=== Processus complet terminé avec succès ! ==="