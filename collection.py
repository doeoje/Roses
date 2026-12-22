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
    limits_of_detection = []
    for s in sets:
        for b in species:
            sum = 0
            n = 0
            controls = get_controls()
            for control in controls:
                if control[0] == s and control[2] == b:
                    if control[1] == '0':
                        continue    
                    sum += float(control[1])
                    n += 1
            if n > 0:    
                avg = sum/n
            else:
                avg = 220000
            limits_of_detection.append([s,b,avg])
            for treatment in treatments:
                if treatment[0] == s and treatment[7] == b and treatment[5] ==0:
                    treatment[5] = 1/avg
                elif treatment[0] == s and treatment[7] == b:
                    treatment[5] = treatment[5]/avg

    

    

    return treatments, limits_of_detection

def get_set_y(treatments, limits_of_detection):
    set_y = []

    with open('Set Y.csv', 'r', newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            set_y.append(row)

    controls = []
    for y in set_y[1:]:
        if y[5] == 'yes' and y[6]== 'yes' and y[7] == 'yes':
            try:
                sample = [y[0],y[1],y[13],float(y[14]),y[15],float(y[11]),10000,y[9],y[12]]
                treatments.append(sample)
            except:
                pass
        if y[5] == 'no' and y[6]== 'yes' and y[7] == 'yes':
            controls.append([y[9],float(y[10])])
    species = sorted(set(controls[i][0] for i in range(len(controls))))
    for sp in species:
        for control in controls:
            if control[0] == species:
                limits_of_detection.append(['Y',control[0],control[1]])
                break
    treatments.sort(key=lambda treatment: (len(treatment[0]), treatment[0], len(treatment[1]), treatment[1]))
    limits_of_detection.sort(key=lambda lod: (len(lod[0]), lod[0], len(lod[1]), lod[1]))
    with open('treatments.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Set', 'Treatment', 'Wavelength','Fluence','Pulse Count', 'Survival Fraction', 'Repetition Rate','Species', 'Burst'])
        writer.writerows(treatments)
    with open('limits_of_detection.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Set', 'Species', 'Limit of Detection'])
        writer.writerows(limits_of_detection)
    return treatments, limits_of_detection