import csv
import numpy as np
import matplotlib.pyplot as plt


with open("MovementDataExample.csv", newline='') as csvfile:
    movementreader = csv.reader(csvfile, delimiter=' ', quotechar='|')
    for row in movementreader:
        print(', '.join(row))