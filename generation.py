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
    ax.errorbar(dense_fluences,survival_10k_mean,yerr=survival_10k_sd,linestyle='-',color='r',capsize=3,label='10kHz Dense Samples',marker='s')
    ax.errorbar(dense_fluences,survival_100k_mean,yerr=survival_100k_sd,linestyle='-',color='b',capsize=3,label='100kHz Dense Samples',marker='o')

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
    ax.errorbar(fluences_10k,survival_10k_mean,yerr=survival_10k_sd,linestyle='--',color='r',capsize=3,label='10k Pulses Sparse Samples',marker='s',markerfacecolor='none')
    ax.errorbar(fluences_100k,survival_100k_mean,yerr=survival_100k_sd,linestyle='--',color='b',capsize=3,label='100k Pulses Sparse Samples',marker='o',markerfacecolor='none')   
    
    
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
            if treatment[Treatment.BURST.value] == '1':
                burst_1.append(treatment)
            elif treatment[Treatment.BURST.value] == '2':
                burst_2.append(treatment)
            elif treatment[Treatment.BURST.value] == '3':
                burst_3.append(treatment)
            elif treatment[Treatment.BURST.value] == '4':
                burst_4.append(treatment)
    fluences_1, mean_1, sd_1 = get_mean_and_std(burst_1)
    fluences_2, mean_2, sd_2 = get_mean_and_std(burst_2)
    fluences_3, mean_3, sd_3 = get_mean_and_std(burst_3)
    fluences_4, mean_4, sd_4 = get_mean_and_std(burst_4)
    fig, ax = plt.subplots()

    ax.errorbar(fluences_1,mean_1,sd_1,linestyle='-',marker='o', label='1 Pulse per Packet')
    ax.errorbar(fluences_2,mean_2,sd_2,linestyle='-',marker='s', label='2 Pulses per Packet', capsize= 3)
    ax.errorbar(fluences_3,mean_3,sd_3,linestyle='-',marker='^', label='3 Pulses per Packet', capsize=3)
    ax.errorbar(fluences_4,mean_4,sd_4,linestyle='-',marker='d', label='4 Pulses per Packet', capsize=3)
    ax.set_yscale("log")
    ax.set_xlabel('Total Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/GHZ_BURST.png')


def get_mean_and_std(subset):
    fluences = sorted(set(subset[i][Treatment.FLUENCE.value] for i in range(len(subset))))
    survival_mean = []
    survival_sd = []
    for fluence in fluences:
        survival = []
        for sample in subset:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        survival_mean.append(np.mean(survival))
        survival_sd.append(np.std(survival))
    return fluences, survival_mean, survival_sd

def repetition_rate(treatments):
    rep_rate_2k = []
    rep_rate_20k = []
    rep_rate_200k = []
    for treatment in treatments:
        if treatment[Treatment.SET.value] == 'W' and treatment[Treatment.PULSE_COUNT.value] == '10000':    
            if treatment[Treatment.REP_RATE.value] == '2000':
                rep_rate_2k.append(treatment)
            elif treatment[Treatment.REP_RATE.value] == '20000':
                rep_rate_20k.append(treatment)
            elif treatment[Treatment.REP_RATE.value] == '200000':
                rep_rate_200k.append(treatment)
    rep_rate_2k_fluences, rep_rate_2k_mean, rep_rate_2k_sd = get_mean_and_std(rep_rate_2k)
    rep_rate_20k_fluences, rep_rate_20k_mean, rep_rate_20k_sd = get_mean_and_std(rep_rate_20k)
    rep_rate_200k_fluences, rep_rate_200k_mean, rep_rate_200k_sd = get_mean_and_std(rep_rate_200k)
    fig, ax = plt.subplots()
    ax.plot(rep_rate_2k_fluences,rep_rate_2k_mean,linestyle='-',marker='o', label='2kHz')
    ax.plot(rep_rate_20k_fluences,rep_rate_20k_mean,linestyle='-',marker='s', label='20kHz')
    ax.plot(rep_rate_200k_fluences,rep_rate_200k_mean,linestyle='-',marker='^', label='200kHz')
    ax.set_yscale("log")
    ax.set_xlabel('Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/REP_RATE.png')

    rep_rate_2k = []
    rep_rate_20k = []
    rep_rate_200k = []
    for treatment in treatments:
        if treatment[Treatment.SET.value] == 'W' and treatment[Treatment.PULSE_COUNT.value] == '100000':    
            if treatment[Treatment.REP_RATE.value] == '2000':
                rep_rate_2k.append(treatment)
            elif treatment[Treatment.REP_RATE.value] == '20000':
                rep_rate_20k.append(treatment)
            elif treatment[Treatment.REP_RATE.value] == '200000':
                rep_rate_200k.append(treatment)
    rep_rate_2k_fluences, rep_rate_2k_mean, rep_rate_2k_sd = get_mean_and_std(rep_rate_2k)
    rep_rate_20k_fluences, rep_rate_20k_mean, rep_rate_20k_sd = get_mean_and_std(rep_rate_20k)
    rep_rate_200k_fluences, rep_rate_200k_mean, rep_rate_200k_sd = get_mean_and_std(rep_rate_200k)
    fig, ax = plt.subplots()
    ax.plot(rep_rate_2k_fluences,rep_rate_2k_mean,linestyle='-',marker='o', label='2 kHz')
    ax.plot(rep_rate_20k_fluences,rep_rate_20k_mean,linestyle='-',marker='s', label='20 kHz')
    ax.plot(rep_rate_200k_fluences,rep_rate_200k_mean,linestyle='-',marker='^', label='200 kHz')
    ax.set_yscale("log")
    ax.set_xlabel('Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/REP_RATE2.png')

def polarization(treatments):
    Linear_5k = []
    Linear_10k = []
    Circular_10k = []
    Linear_5kx2 = []
    Liner_5k_rot_5k = []
    for treatment in treatments:
        if treatment[Treatment.SET.value] == 'Z':
            if treatment[Treatment.PULSE_COUNT.value] == '5000':
                Linear_5k.append(treatment)
            elif treatment[Treatment.PULSE_COUNT.value] == '10000':
                Linear_10k.append(treatment)
            elif treatment[Treatment.PULSE_COUNT.value] == '10000 circular':
                Circular_10k.append(treatment)
            elif treatment[Treatment.PULSE_COUNT.value] == '5000 x2':
                Linear_5kx2.append(treatment)
            elif treatment[Treatment.PULSE_COUNT.value] == '5000, rot, 5000':
                Liner_5k_rot_5k.append(treatment)
    Linear_5k_fluences, Linear_5k_mean, Linear_5k_sd = get_mean_and_std(Linear_5k)
    Linear_10k_fluences, Linear_10k_mean, Linear_10k_sd = get_mean_and_std(Linear_10k)
    Circular_10k_fluences, Circular_10k_mean, Circular_10k_sd = get_mean_and_std(Circular_10k)
    Linear_5kx2_fluences, Linear_5kx2_mean, Linear_5kx2_sd = get_mean_and_std(Linear_5kx2)
    Liner_5k_rot_5k_fluences, Liner_5k_rot_5k_mean, Liner_5k_rot_5k_sd = get_mean_and_std(Liner_5k_rot_5k)

    fig, ax = plt.subplots()
    ax.errorbar(Linear_5k_fluences,Linear_5k_mean,Linear_5k_sd,linestyle='-',marker='^', label='Linear 5k')
    ax.errorbar(Linear_10k_fluences,Linear_10k_mean,Linear_10k_sd,linestyle='-',marker='p', label='Linear 10k')
    ax.errorbar(Circular_10k_fluences,Circular_10k_mean,Circular_10k_sd,linestyle='-',marker='o', label='Circular 10k')
    ax.errorbar(Linear_5kx2_fluences,Linear_5kx2_mean,Linear_5kx2_sd,linestyle='-',marker='s', label='Linear 5k x2')
    ax.errorbar(Liner_5k_rot_5k_fluences,Liner_5k_rot_5k_mean,Liner_5k_rot_5k_sd,linestyle='-',marker='P', label='Linear 5k, rot, 5k')

    ax.set_yscale("log")
    ax.set_xlabel('Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/POLARIZATION.png')

def mirrorVsLens(treatments):
    mirror = []
    lens = []
    lens_100k = []
    mirror_100k = []

    for treatment in treatments:
        if treatment[Treatment.PULSE_COUNT.value] == '10000':
            if treatment[Treatment.SET.value] == 'AD':
                mirror.append(treatment)
            elif treatment[Treatment.SET.value] == 'V':
                lens.append(treatment)
        elif treatment[Treatment.PULSE_COUNT.value] == '100000':
            if treatment[Treatment.SET.value] == 'V':
                lens_100k.append(treatment)
            elif treatment[Treatment.SET.value] == 'AD':
                mirror_100k.append(treatment)
                

    mirror_fluences, mirror_mean, mirror_sd = get_mean_and_std(mirror)
    lens_fluences, lens_mean, lens_sd = get_mean_and_std(lens)
    mirror_100k_fluences, mirror_100k_mean, mirror_100k_sd = get_mean_and_std(mirror_100k)
    lens_100k_fluences, lens_100k_mean, lens_100k_sd = get_mean_and_std(lens_100k)

    fig, ax = plt.subplots()
    ax.errorbar(mirror_fluences,mirror_mean,mirror_sd,linestyle='-',marker='o', label='Parabolic Mirror 10k Pulses',capsize=3)
    ax.errorbar(lens_fluences,lens_mean,lens_sd,linestyle=':',marker='o', label='Lens 10k Pulses',capsize=3,markerfacecolor='none')
    ax.errorbar(mirror_100k_fluences,mirror_100k_mean,mirror_100k_sd,linestyle='-',marker='s', label='Parabolic Mirror 100k Pulses',capsize=3)
    ax.errorbar(lens_100k_fluences,lens_100k_mean,lens_100k_sd,linestyle=':',marker='s', label='Lens 100k Pulses',capsize=3,markerfacecolor='none')
    ax.tick_params(axis='x', rotation=45)
    ax.set_yscale("log")
    ax.set_xlabel('Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.2), ncol = 2, frameon=False)
    fig.savefig(f'plots/MIRROR_VS_LENS.png')

def wavelength(treatments):
    Huntsville_257 = []
    Huntsville_515 = []
    UNL_515 = []
    UNL_1030 = []

    for treatment in treatments:
        if treatment[Treatment.SET.value] == 'T' and treatment[Treatment.WAVELENGTH.value] == '1030':
            UNL_1030.append(treatment)
        elif treatment[Treatment.SET.value] == 'V' and treatment[Treatment.WAVELENGTH.value] == '515':
            UNL_515.append(treatment)
        elif treatment[Treatment.SET.value] == 'AC' and treatment[Treatment.WAVELENGTH.value] == '515':
            Huntsville_515.append(treatment)
        elif treatment[Treatment.SET.value] == 'AC' and treatment[Treatment.WAVELENGTH.value] == '257':
            Huntsville_257.append(treatment)

    # UNL 1030 nm
    UNL_1030_10k = []
    UNL_1030_100k = []
    for sample in UNL_1030:
        if sample[Treatment.PULSE_COUNT.value] == '10000':
            UNL_1030_10k.append(sample)
        elif sample[Treatment.PULSE_COUNT.value] == '100000':
            UNL_1030_100k.append(sample)

    fig, ax = plt.subplots()

    fluences_1030_10k, mean_1030_10k, sd_1030_10k = get_mean_and_std(UNL_1030_10k)
    fluences_1030_100k, mean_1030_100k, sd_1030_100k = get_mean_and_std(UNL_1030_100k)

    ax.errorbar(fluences_1030_10k,mean_1030_10k,sd_1030_10k,linestyle='-',marker='o', label='UNL 1030 nm 10k Pulses',capsize=3, color = 'r')
    ax.errorbar(fluences_1030_100k,mean_1030_100k,sd_1030_100k,linestyle='-',marker='s', label='UNL 1030 nm 100k Pulses',capsize=3, color = 'r')


    UNL_515_10k = []
    UNL_515_100k = []
    UNL_515_1k = []
    for sample in UNL_515:
        if sample[Treatment.PULSE_COUNT.value] == '10000':
            UNL_515_10k.append(sample)
        elif sample[Treatment.PULSE_COUNT.value] == '100000':
            UNL_515_100k.append(sample)
        elif sample[Treatment.PULSE_COUNT.value] == '1000':
            UNL_515_1k.append(sample)
    fluences_515_10k, mean_515_10k, sd_515_10k = get_mean_and_std(UNL_515_10k)
    fluences_515_100k, mean_515_100k, sd_515_100k = get_mean_and_std(UNL_515_100k)
    fluences_515_1k, mean_515_1k, sd_515_1k = get_mean_and_std(UNL_515_1k)

    ax.errorbar(fluences_515_10k,mean_515_10k,sd_515_10k,linestyle='-',marker='o', label='UNL 515 nm 10k Pulses',capsize=3, color = 'g')
    ax.errorbar(fluences_515_100k,mean_515_100k,sd_515_100k,linestyle='-',marker='s', label='UNL 515 nm 100k Pulses',capsize=3, color = 'g')
    ax.errorbar(fluences_515_1k,mean_515_1k,sd_515_1k,linestyle='-',marker='^', label='UNL 515 nm 1k Pulses',capsize=3, color = 'g')

    Huntsville_515_8506 = []
    for sample in Huntsville_515:
        if sample[Treatment.PULSE_COUNT.value] == '8506' and sample[Treatment.BURST.value] == '1':
            Huntsville_515_8506.append(sample)
    fluences_515_8506, mean_515_8506, sd_515_8506 = get_mean_and_std(Huntsville_515_8506)
    ax.errorbar(fluences_515_8506,mean_515_8506,sd_515_8506,linestyle=':',marker='o', label='Huntsville 515 nm 8506 Pulses',capsize=3, color = 'g',markerfacecolor='none')

    Huntsville_257_851 = []
    Huntsville_257_8506 = []
    for sample in Huntsville_257:
        if sample[Treatment.PULSE_COUNT.value] == '851':
            Huntsville_257_851.append(sample)
        elif sample[Treatment.PULSE_COUNT.value] == '8506':
            Huntsville_257_8506.append(sample)
    fluences_257_851, mean_257_851, sd_257_851 = get_mean_and_std(Huntsville_257_851)
    fluences_257_8506, mean_257_8506, sd_257_8506 = get_mean_and_std(Huntsville_257_8506)
    ax.errorbar(fluences_257_851,mean_257_851,sd_257_851,linestyle=':',marker='o', label='Huntsville 257 nm 851 Pulses',capsize=3, color = 'b',markerfacecolor='none')
    ax.errorbar(fluences_257_8506,mean_257_8506 ,sd_257_8506,linestyle=':',marker='s', label='Huntsville 257 nm 8506 Pulses',capsize=3, color = 'b',markerfacecolor='none')




    ax.set_yscale("log")
    ax.set_xlabel('Peak Fluence (J/cm2)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.2), ncol = 3, frameon=False, fontsize=8)
    ax.tick_params(axis='x', rotation=45)
    fig.savefig(f'plots/WAVELENGTH.png')


        


