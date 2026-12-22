import csv

from enum import Enum




def read_data_and_metadata():
    data = []
    metadata = []

    with open('Data.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            data.append(row)

    with open('Metadata.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            metadata.append(row)

    return data, metadata


def get_controls():
    data, metadata = read_data_and_metadata()
    controls = []
    for m in metadata[1:]:
        for d in data[1:]:
            if m[0] == d[0] and m[1] == d[4]:
                try:
                    survival_fraction = float(d[3])
                    if d[5] == 'no' and d[6] == 'yes' and d[7] == 'yes':
                        controls.append([m[0], d[3], d[10]])
                except:
                    pass
    return controls

def get_treatments():
    data, metadata = read_data_and_metadata()
    treatments = []
    for m in metadata:
        for d in data:
            if m[0] == d[0] and m[1] == d[4]:
                try:
                    survival_fraction = float(d[3])
                    fluence = float(m[3])
                    if d[5] == 'yes':
                        treatments.append([m[0], m[1], m[2], fluence, m[4], survival_fraction, d[9], d[10],d[11]])
                except:
                    pass
    sets = sorted(set(treatments[i][0] for i in range(len(treatments))))
    species = sorted(set(treatments[i][7] for i in range(len(treatments))))
    for s in sets:
        for b in species:
            sum = 0
            n = 0
            controls = get_controls()
            for control in controls:
                if control[0] == s and control[2] == b:
                    sum += float(control[1])
                    n += 1
            if n > 0:    
                avg = sum/n
            else:
                avg = 220000
            for treatment in treatments:
                if treatment[0] == s and treatment[7] == b and treatment[5] ==0:
                    treatment[5] = 1/avg
                elif treatment[0] == s and treatment[7] == b:
                    treatment[5] = treatment[5]/avg
                
    return treatments
