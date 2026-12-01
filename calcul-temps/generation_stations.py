import numpy as np
import random as rd
a=7500
b=20000
c=22000
l=1000 #m
n=5
loc_seisme = np.array([a,b,c])
#génération de coordonnées aléatoires pour les stations
positions_stations = [[rd.uniform(500, 1500), rd.uniform(b-l, b+l), rd.uniform(c-l, c+l)] for i in range(n)]
np.savetxt("position_station2.txt", positions_stations)

