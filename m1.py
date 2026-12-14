import numpy as np
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

extracted_objs = []

with open("Milestone1_input.json", "r", encoding = "utf-8") as file:
    data = json.load(file)
    for line in file:
        json_obj = json.loads(line)
        extracted_objs.append(json_obj)

sides = []
cares = []

def loadData(data, rows):
    for i in data:
        sides.append(i["side"])
        print(i)
        cares.append(i["care_areas"])

for i in data:
        sides.append(i["side"])
        cares.append(i["care_areas"])

print(sides)
print(cares[0])

care1 = cares[0]
print(care1[0])

#print (data)
row1 = data[0]
print(row1["side"])


def optimal_calculator(sides, cares):
    optimal_areas = []
    windows = []
    for i in cares:
        for A in i:
            areaOfwind = A[2]-A[0] * A[3] - A[0]
            windows.append(areaOfwind)

    for i in range(len(sides)):
        numberOfhex = 0
        
        for A in windows:
            areaOfhex = (((3*1.7)/2) * sides[i]*sides[i])
            numberOfhex = numberOfhex + (A / areaOfhex)
            print(numberOfhex)
        optimal_areas.append(numberOfhex)

    print(optimal_areas)
    return optimal_areas

def checkCorners(cx, cy, a, max_x, min_x, max_y, min_y):
    if cx + a/4 < max_x or cx - a/4 >min_x or cy + a/4 < max_y or cy - a/4 > min_y:
        return 1
    x = math.sqrt(3)/2
    if cx + x < max_x or cx - x > min_x or cy + x < max_y or cy - x > min_y:
        return 1
    return 0

def placeHex(min_x, max_x, min_y, max_y):
