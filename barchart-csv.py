import csv
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
plt.style.use('ggplot')
#Standard library read CSV file


with open('motogp_vueltas.csv', mode='r', encoding='utf-8') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    vueltas = []
    pb = []
    mm = []
    jm = []
    for row in csv_reader:
        vueltas.append(int(row['Vuelta']))
        pb.append(float(row['Bagnaia']) - 60)
        mm.append(float(row['Marc Marquez']) - 60)
        jm.append(float(row['Jorge Martin']) -60)

    
#Pandas read CSV file
data = pd.read_csv('motogp_vueltas.csv')    
vueltas = data['Vuelta'].to_list()
pb = (data['Bagnaia'] - 60).to_list()
mm = (data['Marc Marquez'] - 60).to_list()
jm = (data['Jorge Martin'] - 60).to_list()    
    
width = 0.25 
x_indexes = np.arange(len(vueltas)) 
y_indexes = np.arange(33.2, 35.3, 0.2)
plt.bar(x_indexes - width, pb, width=width, color="#CB1517", label='Bagnaia')
plt.bar(x_indexes, jm, width=width, color="#8C50B9", label='Jorge Martin')
plt.bar(x_indexes + width, mm, width=width, color="#95B0E7", label='Marc Marquez')
plt.ylim(33.2, 35.2)

plt.legend()
plt.xticks(ticks=x_indexes, labels=vueltas)
plt.yticks(ticks=y_indexes, labels=[f"{y:.1f}" for y in y_indexes])
plt.title("Vueltas MotoGP 2024 - Jerez")
plt.xlabel("Vuelta")
plt.ylabel("Tiempo (s)")
plt.tight_layout()
#plt.savefig('motogp_vueltas.png')
plt.show()