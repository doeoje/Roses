import matplotlib.pyplot as plt
from enum import Enum
import numpy as np

class Treatment(Enum):
    SET = 0
    TREATMENT = 1
    WAVELENGTH = 2
    FLUENCE = 3
    PULSE_COUNT = 4
    SURVIVAL_FRACTION = 5
    REP_RATE = 6
    SPECIES = 7
    BURST = 8

def plot_dense_samples(treatments):
    fig, ax = plt.subplots()
    dense_samples = []
    sparse_samples = []
    for treatment in treatments:
        if treatment[Treatment.SET.value] == "AB":
            
            if treatment[Treatment.SPECIES.value] == 'pumilus dense':
                dense_samples.append(treatment)
            if treatment[Treatment.SPECIES.value] == 'pumilus sparse':
                sparse_samples.append(treatment)

    # Plot dense samples
    dense_fluences = sorted(set(dense_samples[i][Treatment.FLUENCE.value] for i in range(len(dense_samples))))
    samples_10k =[]
    samples_100k =[]
    for sample in dense_samples:
        if sample[Treatment.PULSE_COUNT.value] == '10000':
            samples_10k.append(sample)
        if sample[Treatment.PULSE_COUNT.value] == '100000':
            samples_100k.append(sample)

    survival_10k_mean = []
    survival_10k_sd = []
    survival_100k_mean = []
    survival_100k_sd = []
    for fluence in dense_fluences:
        survival = []
        for sample in samples_10k:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        survival_10k_mean.append(np.mean(survival))
        survival_10k_sd.append(np.std(survival))
        
        survival = []
        for sample in samples_100k:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        survival_100k_mean.append(np.mean(survival))
        survival_100k_sd.append(np.std(survival))
    ax.errorbar(dense_fluences,survival_10k_mean,yerr=survival_10k_sd,elinestyle='-',color='r',capsize=3,label='10kHz Dense Samples',marker='s')
    ax.errorbar(dense_fluences,survival_100k_mean,yerr=survival_100k_sd,elinestyle='-',color='b',capsize=3,label='100kHz Dense Samples',marker='o')

     # Plot sparse samples
    sparse_fluences = sorted(set(sparse_samples[i][Treatment.FLUENCE.value] for i in range(len(sparse_samples))))
    samples_10k =[]
    samples_100k =[]
    for sample in sparse_samples:
        if sample[Treatment.PULSE_COUNT.value] == '10000':
            samples_10k.append(sample)
        if sample[Treatment.PULSE_COUNT.value] == '100000':
            samples_100k.append(sample)

    survival_10k_mean = []
    survival_10k_sd = []
    survival_100k_mean = []
    survival_100k_sd = []
    fluences_10k = []
    fluences_100k = []
    for fluence in sparse_fluences:
        survival = []
        for sample in samples_10k:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        if len(survival) > 0 :
            survival_10k_mean.append(np.mean(survival))
            survival_10k_sd.append(np.std(survival))
            fluences_10k.append(fluence)
        
        survival = []
        for sample in samples_100k:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        if len(survival) > 0 :
            survival_100k_mean.append(np.mean(survival))
            survival_100k_sd.append(np.std(survival))
            fluences_100k.append(fluence)
    ax.errorbar(fluences_10k,survival_10k_mean,yerr=survival_10k_sd,elinestyle='--', linestyle='--',color='r',capsize=3,label='10kHz Sparse Samples',marker='s',markerfacecolor='none')
    ax.errorbar(fluences_100k,survival_100k_mean,yerr=survival_100k_sd,elinestyle='--',linestyle='--',color='b',capsize=3,label='100kHz Sparse Samples',marker='o',markerfacecolor='none')   
    
    
    ax.set_yscale("log")
    ax.set_xlabel('Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/SET_AB_PUMILUS.png')


        

def GHZ_burst(treatments):
    burst_1 = []
    burst_2 = []
    burst_3 = []
    burst_4 = []
    for treatment in treatments:
        if(treatment[Treatment.SET.value] == 'AC'):    
            match treatment[Treatment.BURST.value]:
                case '1':
                    burst_1.append(treatment)
                case '2':
                    burst_2.append(treatment)
                case '3':
                    burst_3.append(treatment)
                case '4':
                    burst_4.append(treatment)
                case _:
                    pass
    fluences_1, mean_1, sd_1 = get_mean_and_std(burst_1)
    fluences_2, mean_2, sd_2 = get_mean_and_std(burst_2)
    fluences_3, mean_3, sd_3 = get_mean_and_std(burst_3)
    fluences_4, mean_4, sd_4 = get_mean_and_std(burst_4)
    fig, ax = plt.subplots()

    #ax.errorbar(fluences_1,mean_1,sd_1,linestyle='-',marker='o', label='1 Pulse per Packet')
    ax.errorbar(fluences_2,mean_2,sd_2,linestyle='-',marker='s', label='2 Pulses per Packet', capsize= 3)
    #ax.errorbar(fluences_3,mean_3,sd_3,linestyle='-',marker='^', label='3 Pulses per Packet', capsize=3)
   # ax.errorbar(fluences_4,mean_4,sd_4,linestyle='-',marker='d', label='4 Pulses per Packet', capsize=3)

    ax.set_yscale("log")
    ax.set_xlabel('Total Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/GHZ_BURST.png')


def get_mean_and_std(burst_1):
    fluences = sorted(set(burst_1[i][Treatment.FLUENCE.value] for i in range(len(burst_1))))
    survival_mean = []
    survival_sd = []
    for fluence in fluences:
        survival = []
        for sample in burst_1:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        survival_mean.append(np.mean(survival))
        survival_sd.append(np.std(survival))
    return fluences, survival_mean, survival_sd

    
            








        


