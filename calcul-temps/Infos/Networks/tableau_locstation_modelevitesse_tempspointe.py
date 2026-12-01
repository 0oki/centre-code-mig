import pandas as pd
import numpy as np


#import des fichiers des réseaux
res1K=pd.read_csv("Infos/Networks/reseau1K.txt", sep='\t', index_col='Station code ')
res1K['Reseau']=['1K' for _ in range(len(res1K))]

resFO=pd.read_csv('Infos/Networks/reseauFO.txt', sep='\t', index_col='Station code ')
resFO['Reseau']=['FO' for _ in range(len(resFO))]

resFR=pd.read_csv('Infos/Networks/reseauFR.txt', sep='\t', index_col='Station code ')
resFR['Reseau']=['FR' for _ in range(len(resFR))]

resLE=pd.read_csv('Infos/Networks/reseauLE.txt', sep='\t', index_col='Station code ')
resLE['Reseau']=['LE' for _ in range(len(resLE))]

resRA=pd.read_csv('Infos/Networks/reseauRA.txt', sep='\t', index_col='Station code ')
resRA['Reseau']=['RA' for _ in range(len(resRA))]

#tables des données sur la localisation des stations
df_stations=pd.concat([res1K, resFO, resFR, resLE, resRA])
df_stations.index=df_stations.index.str.strip()
df_stations.columns=df_stations.columns.str.strip()

#données liées au séisme de Rottershofen
donnees_seisme=pd.read_csv("Infos/Networks/donnees_seisme_Rittershofen_12_12_2025.csv")
donnees_seisme[["Reseau", "Station"]] = donnees_seisme["Station"].str.split(".", expand=True)
donnees_seisme.set_index('Station', inplace=True)
donnees_seisme=donnees_seisme[(donnees_seisme['Onde_P'].notna()) & (donnees_seisme['Onde_S'].notna())]
donnees_seisme["Onde_P_seconde"] = pd.to_timedelta(donnees_seisme["Onde_P"]).dt.total_seconds()
donnees_seisme["Onde_S_seconde"] = pd.to_timedelta(donnees_seisme["Onde_S"]).dt.total_seconds()

#sélection dans la table des données
df_selection=df_stations[df_stations.index.isin(donnees_seisme.index)]
df_selection[['tp','ts']]=donnees_seisme[['Onde_P_seconde', 'Onde_S_seconde']]

#transformation latitude longitude en longeur
latitude_min=min(df_selection['Latitude'])
longitude_min=min(df_selection['Longitude'])
latitude_origine=latitude_min-0.1
longitude_origine=longitude_min-0.1
RT=6400*10**3 #rayon de la terre en mètre

def conversion_into_XY(latitude,longitude):
    x=RT*np.sin(latitude_origine*2*np.pi/360)*(longitude-longitude_origine)*2*np.pi/360 #problématique dans la formule je pense
    y=RT*(latitude-latitude_origine)*2*np.pi/360
    return x,y

def conversion_into_latlong(x,y):
    longitude=x*360/(RT*2*np.pi*np.sin(latitude_origine*2*np.pi/360))+longitude_origine
    latitude=y*360/(2*np.pi*RT)+latitude_origine
    return latitude,longitude

print(conversion_into_latlong(23000,20000))

#crétation des colonnes de conversion (position X et Y) et Z (en dur)
df_selection['X']=conversion_into_XY(df_selection['Latitude'],df_selection['Longitude'])[0]
df_selection['Y']=conversion_into_XY(df_selection['Latitude'],df_selection['Longitude'])[1]
df_selection['Z']=[500 for _ in range(len(df_selection))]

#création des fichiers txt associés aux données
df_selection[['tp','ts']].to_csv('temps_pointe.txt', sep='\t', index=False, header=False)
df_selection[['Z','X','Y']].to_csv('position_station.txt', sep='\t', index=False, header=False)


# Modèle vitesse
# Lecture
df_model_vitesse=pd.read_csv('Velocity_model.csv', sep=None, engine='python')

df_model_vitesse=df_model_vitesse.rename(columns={'Depth in GRT1 (m TVD MSL)':'Profondeur'})
df_model_vitesse['Vp/Vs']=df_model_vitesse['Vp/Vs'].str.replace(',','.')
df_model_vitesse['Profondeur']=df_model_vitesse['Profondeur']+500

#création fichier
with open('model_vitesse.txt', 'w') as f:
    for i_couche in range(len(df_model_vitesse)):
        if df_model_vitesse.iloc[i_couche]['Profondeur']>500:
            f.write(str(df_model_vitesse.iloc[i_couche]['Vp (m/s)']) + '\n')
            f.write(df_model_vitesse.iloc[i_couche]['Vp/Vs'] + '\n')
            f.write(str(df_model_vitesse.iloc[i_couche]['Profondeur']) + '\n')