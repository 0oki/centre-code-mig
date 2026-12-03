import numpy as np
from fteik import compute_traveltimes, interpolator
import pandas as pd
from speed_model import load_txt, build_velocity
from parameters import steps, nx, ny, nz, src_syn, stations_syn_man, stations_syn_imp, nb_stations

def load_files(respath, locpath, timepath, nb_stations): 
    """
    Permet d'importer source, localisation des récepteurs, temps d'observations pour un séisme réel. (un seul !)
    Doit encore être adapté pour recevoir plusieurs séismes.
    """

    # Importation de la source
    with open(respath, "r") as f:
        row = f.readlines()
    res = row[0].strip().split()
    loc = [float(res[k]) for k in range(3)]

    src = np.array([(loc[2] + 500,loc[0],loc[1])])

    # Importation du temps d'origine
    t0 = float(res[3])

    # Importation des temps observés
    with open(timepath, "r") as f:
        rows = f.readlines()

    tpo, tso = np.array([float(rows[k].strip().split()[0]) for k in range(nb_stations)]) - t0, \
        np.array([float(rows[k].strip().split()[1]) for k in range(nb_stations)]) - t0

    # Importation des localisations des stations
    recepteurs = pd.read_csv(locpath, sep=r"\s+", decimal=".", header=None).iloc[:nb_stations]
    recepteurs = recepteurs.to_numpy(dtype=float)

    return src, recepteurs, (tpo, tso)

def time_calculation(steps, ny, nx, velpath, synthetic=False, loadres=None, src=None, recepteurs=None, reception=False, txt=False, manuel=True, nb_stations=0, locpath=stations_syn_imp):
    """
    --steps : (dz, dx, dy) indiqués dans parameters.py
    --ny, nx : idem
    --velpath : chemin vers le fichier csv contenant le modèle de vitesse (construction du tableau adaptée à la forme du présent csv !)
    --z_bottom : profondeur maximale de travail. Permet de déterminer la valeur de nz. Indiqué dans parameters.py
    --synthetic : mettre True si travail sur séismes synthétiques. Dans ce cas, ne pas remplir loadres.
    --reception : mettre True si demande de récupérer des temps de réception depuis des stations. 
    Dans ce cas, remplir récepteurs si pas d'importation extérieure (tableau numpy (nb_stations, 3))
    // IMPORTANT : pour l'instant la fonction ne gère qu'une seule liste de récepteurs commune à tous les séismes.
    --src : array de tuples (z,x,y) de coordonnées de séismes.
    --txt : mettre True pour renvoyer un fichier comme temps_pointe.txt. Ne traite qu'un seul séisme à la fois.
    --manuel : pour prendre des stations manuellement (True) ou charger des stations extérieures (format npy)

    --La fonction enregistre les grilles numpy de temps de réception dans le dossier grilles-temps sous le format "numéro_type_z-x-y". 
    --Elle enregistre les temps de réception dans des tableaux numpy dans temps-reception sous le format "numéro_type_z-x-y". 
    Ce sont des array (nb_seismes, nb_stations). Chaque élément comporte l'ensemble des temps de réception pour un séisme, dans l'ordre des stations.
    --Elle calcule et renvoie les résidus si travail sur séismes réels.

    """
    dz, dx, dy = steps

    # Modèle de vitesse
    layers = load_txt(velpath)
    vel_vp = build_velocity(layers,"vp",dz,nx,ny,nz)
    vel_vs = build_velocity(layers,"vs",dz,nx,ny,nz)

    # Si l'on importe des données de l'extérieur
    if not synthetic:
        src, recepteurs, (tpo, tso) = loadres

    if not manuel:
        recepteurs = pd.read_csv(locpath, sep=r"\s+", header=None).iloc[:nb_stations]
        recepteurs = recepteurs.to_numpy(dtype=float)

   
    # Grilles de temps
    tt_vp = np.array([compute_traveltimes(vel_vp, source, (dz, dx, dy), nsweep=1, eps=5.0) for source in src])
    tt_vs = np.array([compute_traveltimes(vel_vs, source, (dz, dx, dy), nsweep=1, eps=5.0) for source in src])

    # Temps calculés
    if reception:
        f_vp = np.array([interpolator(ttp, (dz, dx, dy)) for ttp in tt_vp])
        f_vs = np.array([interpolator(tts, (dz, dx, dy)) for tts in tt_vs])
        tpc = np.array([fp(recepteurs) for fp in f_vp])
        tsc = np.array([fs(recepteurs) for fs in f_vs])


    # Écriture des fichiers
    for i in range(len(src)):
        # Je commente les grilles de temps parce qu'elles sont ABSOLUMENT ÉNORMES (plusieurs centaines de Mo) donc ne les sauvegarder que si ABSOLUMENT NÉCESSAIRE.
        #np.save(f"grilles-temps/{i+1}_p_{src[i][0]}-{src[i][1]}-{src[i][2]}.npy", tt_vp)    
        #np.save(f"grilles-temps/{i+1}_s_{src[i][0]}-{src[i][1]}-{src[i][2]}.npy", tt_vs)
        np.save(f"temps-reception/tpc.npy", tpc)
        np.save(f"temps-reception/tsc.npy", tsc)

    if txt:
        tt = np.concatenate((tpc.T, tsc.T), axis=1)
        np.savetxt("temps-reception/temps_calcules.txt",tt)

    # Renvoi des résidus
    if not synthetic:
        res_p = tpo - tpc
        res_s = tso - tsc
        np.save("graphes-residus/recepteurs.npy",recepteurs)
        np.save("temps-reception/tpo.npy",tpo)
        np.save("temps-reception/tso.npy",tso)
        np.save("graphes-residus/src.npy",src)
        print(res_p, res_s)
        

def main():
    """
    Exemple d'instruction pour des séismes synthétiques :
    time_calculation(steps, ny, nx, "Velocity_model.csv", synthetic=True, src=src_syn, reception=True, recepteurs=stations_syn)
    ``

    Exemple d'instruction pour des séismes non synthétiques :
    loadres = load_files("resultat_loc.txt", "position_station.txt", "temps_pointe.txt", 3)
    time_calculation(steps, ny, nx, "Velocity_model.csv", synthetic=False, )

    """

    '''À décommenter pour travailler sur des séismes synthétiques'''
    #time_calculation(steps,ny,nx,"modeles-vitesse/mdv_rth.txt", synthetic=True, src=src_syn, reception=True, txt=True, manuel=False, nb_stations=nb_stations)

    '''À décommenter pour travailler sur des séismes réels'''
    loadres = load_files("pb-inverse/resultat_loc", "pos-stations/position_stations.txt", "temps-reception/temps_pointe.txt", nb_stations=nb_stations)
    time_calculation(steps, ny, nx, "modeles-vitesse/rmodified_mdv_rth2.txt", loadres=loadres,  synthetic=False, reception=True, manuel=True, nb_stations=nb_stations)

main()