import pandas as pd
import numpy as np

# Conversion lat,long / mètres
def conversion_into_XY(latitude, longitude, latitude_ref, latitude_origine, longitude_origine, RT):
    x = RT * np.cos(np.radians(latitude_ref)) * np.radians(longitude - longitude_origine)
    y = RT * np.radians(latitude - latitude_origine)
    return x, y


def conversion_into_latlong(x, y, latitude_ref, latitude_origine, longitude_origine, RT):
    longitude = np.degrees(x / (RT * np.cos(np.radians(latitude_ref)))) + longitude_origine
    latitude = np.degrees(y / RT) + latitude_origine
    return latitude, longitude


# 1. Import des fichiers des réseaux
def importation_seisme_reseaux():

    reseaux = ["1K", "FO", "FR", "LE", "RA"]
    dfs_reseaux = []
    for res in reseaux:
        df_tmp = pd.read_csv(f"Infos/Networks/reseau{res}.txt", sep="\t")
        df_tmp.columns = df_tmp.columns.str.strip()
        df_tmp["Station"] = df_tmp["Station code"].astype(str).str.strip()
        df_tmp["Reseau"] = res
        dfs_reseaux.append(df_tmp)

    df_stations = pd.concat(dfs_reseaux, ignore_index=True)
    df_stations = df_stations.drop_duplicates(subset=["Reseau", "Station"], keep="first")

    # 2. Données liées au séisme de Rittershofen
    donnees_seisme = pd.read_csv("Infos/Networks/donnees_seisme_Rittershofen_12_12_2025.csv")
    donnees_seisme[["Reseau", "Station"]] = donnees_seisme["Station"].str.split(".", expand=True)
    donnees_seisme["Reseau"] = donnees_seisme["Reseau"].str.strip()
    donnees_seisme["Station"] = donnees_seisme["Station"].str.strip()

    donnees_seisme = donnees_seisme[
        donnees_seisme["Onde_P"].notna() & donnees_seisme["Onde_S"].notna()
    ].copy()
    donnees_seisme["tp"] = pd.to_timedelta(donnees_seisme["Onde_P"]).dt.total_seconds()
    donnees_seisme["ts"] = pd.to_timedelta(donnees_seisme["Onde_S"]).dt.total_seconds()
    donnees_seisme = donnees_seisme.drop_duplicates(subset=["Reseau", "Station"], keep="first")

    # 3. Fusion stricte sur (Reseau, Station) pour garantir la correspondance 1-pour-1
    df_selection = pd.merge(
        donnees_seisme[["Reseau", "Station", "tp", "ts"]],
        df_stations[["Reseau", "Station", "Latitude", "Longitude"]],
        on=["Reseau", "Station"],
        how="inner",
    )

    # 4. Transformation latitude/longitude en coordonnées locales (X, Y, Z)
    latitude_min = df_selection["Latitude"].min()
    longitude_min = df_selection["Longitude"].min()
    latitude_origine = latitude_min - 0.1
    longitude_origine = longitude_min - 0.1
    latitude_ref = df_selection["Latitude"].mean()  # Latitude centrale du réseau
    RT = 6_400_000.0  # Rayon de la Terre en mètres




    df_selection["X"], df_selection["Y"] = conversion_into_XY(
        df_selection["Latitude"], df_selection["Longitude"],
        latitude_ref, latitude_origine, longitude_origine, RT
    )
    df_selection["Z"] = 500.0

    # 5. Suppression automatique des éventuels doublons de coordonnées (stations colocalisées)
    df_selection = df_selection.drop_duplicates(subset=["X", "Y", "Z"], keep="first").reset_index(drop=True)

    print(f"Nombre de stations uniques retenues : {len(df_selection)}")
    print(df_selection[["Reseau", "Station", "X", "Y", "Z", "tp", "ts"]])

    # 6. Export des fichiers d'entrée pour le solveur Fortran
    df_selection[["tp", "ts"]].to_csv("temps-reception/temps_pointe.txt", sep="\t", index=False, header=False)
    df_selection[["Z", "X", "Y"]].to_csv("pos-stations/position_stations.txt", sep="\t", index=False, header=False)

# 7. Modèle de vitesse
def construction_modele(input,output):

    df_mdv = pd.read_csv(input, sep=None, engine="python")
    df_mdv = df_mdv.rename(columns={"Depth in GRT1 (m TVD MSL)": "Profondeur"})
    df_mdv["Vp/Vs"] = df_mdv["Vp/Vs"].astype(str).str.replace(",", ".")
    df_mdv["Profondeur"] = df_mdv["Profondeur"] + 500

    with open(output, "w") as f:
        for _, row in df_mdv[df_mdv["Profondeur"] > 500].iterrows():
            f.write(f"{row['Vp (m/s)']}\n")
            f.write(f"{row['Vp/Vs']}\n")
            f.write(f"{row['Profondeur']}\n")


'''À décommenter si besoin pour reconstruire le modèle de vitesse de Rittershofen'''
#construction_modele("Velocity_model.csv", "mdv_rth.txt")

'''À décommenter pour un séisme réel'''
importation_seisme_reseaux()