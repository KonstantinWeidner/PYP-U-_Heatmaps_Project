import csv
import numpy as np
import matplotlib.pyplot as plt

x, y = [], []


with open("MovementDataExample.csv", newline="") as csvfile:
    movementreader = csv.reader(csvfile, delimiter=";")
    next(movementreader) #überschrift zeile skippen, erklärt bis dato noch die zeileninhalte, bei zukünftigen exporten weg lassen

    for row in movementreader:
        x.append(float(row[2]))
        y.append(float(row[4]))

plt.scatter(x, y, color='red')

plt.xlim(0, 250)
plt.ylim(0, 250)

plt.xlabel("x")
plt.ylabel("y")

plt.show