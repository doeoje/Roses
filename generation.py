import matplotlib.pyplot as plt
from enum import Enum
import numpy as np

plt.rcParams['lines.markersize'] = 8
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

def plot_dense_samples(treatments,limits_of_detection):
    dense_samples_10k= []
    dense_samples_100k= []
    sparse_samples_10k = []
    sparse_samples_100k = []
    for treatment in treatments:
        if treatment[Treatment.SET.value] == "AB":
            if treatment[Treatment.SPECIES.value] == 'pumilus dense':
                if treatment[Treatment.PULSE_COUNT.value] == '10000':
                    dense_samples_10k.append(treatment)
                elif treatment[Treatment.PULSE_COUNT.value] == '100000':
                    dense_samples_100k.append(treatment)
            if treatment[Treatment.SPECIES.value] == 'pumilus sparse':
                if treatment[Treatment.PULSE_COUNT.value] == '10000':
                    sparse_samples_10k.append(treatment)
                elif treatment[Treatment.PULSE_COUNT.value] == '100000':
                    sparse_samples_100k.append(treatment)
    dense_fluences_10k, dense_survival_10k_mean, dense_survival_10k_sd = get_mean_and_max_and_min(dense_samples_10k)
    dense_fluences_100k, dense_survival_100k_mean, dense_survival_100k_sd = get_mean_and_max_and_min(dense_samples_100k)
    sparse_fluences_10k, sparse_survival_10k_mean, sparse_survival_10k_sd = get_mean_and_max_and_min(sparse_samples_10k)
    sparse_fluences_100k, sparse_survival_100k_mean, sparse_survival_100k_sd = get_mean_and_max_and_min(sparse_samples_100k)
    fig, ax = plt.subplots()
    ax.errorbar(sparse_fluences_10k,sparse_survival_10k_mean,yerr=sparse_survival_10k_sd,linestyle='--',color='g',capsize=3,label='Sparse, Pulse Count 10,000',marker='s',markerfacecolor='none')
    ax.errorbar(sparse_fluences_100k,sparse_survival_100k_mean,yerr=sparse_survival_100k_sd,linestyle='--',color='b',capsize=3,label='Sparse, Pulse Count 100,000',marker='o',markerfacecolor='none')
    ax.errorbar(dense_fluences_10k,dense_survival_10k_mean,yerr=dense_survival_10k_sd,linestyle='-',color='g',capsize=3,label='Dense, Pulse Count 10,000',marker='s')
    ax.errorbar(dense_fluences_100k,dense_survival_100k_mean,yerr=dense_survival_100k_sd,linestyle='-',color='b',capsize=3,label='Dense, Pulse Count 100,000',marker='o')
    ax.set_yscale("log")
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')

    for limit in limits_of_detection:
        if limit[0] == 'AB' and limit[1] == 'pumilus dense':
            ax.axhline(y=1/limit[2], color='r', linestyle='--', label=f'Limit of Detection for Dense')
        if limit[0] == 'AB' and limit[1] == 'pumilus sparse':
            ax.axhline(y=1/limit[2], color='orange', linestyle='--', label=f'Limit of Detection for Sparse')

    ax.legend(loc='center left', bbox_to_anchor=(1.02, .5))
    fig.savefig(f'plots/SET_AB_PUMILUS.tiff', bbox_inches='tight')


        

def GHZ_burst(treatments,limits_of_detection):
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
    fluences_1, mean_1, sd_1 = get_mean_and_max_and_min(burst_1)
    fluences_2, mean_2, sd_2 = get_mean_and_max_and_min(burst_2)
    fluences_3, mean_3, sd_3 = get_mean_and_max_and_min(burst_3)
    fluences_4, mean_4, sd_4 = get_mean_and_max_and_min(burst_4)
    fig, ax = plt.subplots()

    ax.errorbar(fluences_1,mean_1,sd_1,linestyle='-',marker='o', label='1 Pulse per Burst')
    ax.errorbar(fluences_2,mean_2,sd_2,linestyle='-',marker='s', label='2 Pulses per Burst', capsize= 3)
    ax.errorbar(fluences_3,mean_3,sd_3,linestyle='-',marker='^', label='3 Pulses per Burst', capsize=3)
    ax.errorbar(fluences_4,mean_4,sd_4,linestyle='-',marker='d', label='4 Pulses per Burst', capsize=3)
    ax.set_yscale("log")
    ax.set_xlabel(r'Total Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')

    for limit in limits_of_detection:
        if limit[0] == 'AC' and limit[1] == 'Subtilis':
            ax.axhline(1/limit[2], linestyle='--', color='r',label='Limit of Detection')
            break
    ax.legend(loc ='center left', bbox_to_anchor=(1.02, .5))
    fig.savefig(f'plots/GHZ_BURST.tiff', bbox_inches='tight')


def get_mean_and_max_and_min(subset):
    fluences = sorted(set(subset[i][Treatment.FLUENCE.value] for i in range(len(subset))))
    survival_mean = []
    survival_extremes = []
    for fluence in fluences:
        survival = []
        for sample in subset:
            if sample[Treatment.FLUENCE.value] == fluence:
                survival.append(sample[Treatment.SURVIVAL_FRACTION.value])
        survival_mean.append(np.mean(survival))
        survival_min = np.abs(np.mean(survival)- np.min(survival))
        survival_max = np.abs(np.mean(survival) - np.max(survival))
        survival_extremes.append([survival_min,survival_max])
    return fluences, survival_mean, list(zip(*survival_extremes))

def repetition_rate(treatments,limits_of_detection):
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
    rep_rate_2k_fluences, rep_rate_2k_mean, rep_rate_2k_sd = get_mean_and_max_and_min(rep_rate_2k)
    rep_rate_20k_fluences, rep_rate_20k_mean, rep_rate_20k_sd = get_mean_and_max_and_min(rep_rate_20k)
    rep_rate_200k_fluences, rep_rate_200k_mean, rep_rate_200k_sd = get_mean_and_max_and_min(rep_rate_200k)
    fig, ax = plt.subplots()
    ax.plot(rep_rate_2k_fluences,rep_rate_2k_mean,linestyle='-',marker='o', label='2 kHz')
    ax.plot(rep_rate_20k_fluences,rep_rate_20k_mean,linestyle='-',marker='s', label='20 kHz')
    ax.plot(rep_rate_200k_fluences,rep_rate_200k_mean,linestyle='-',marker='^', label='200 kHz')
    ax.set_yscale("log")
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')

    ax.legend(loc ='center left', bbox_to_anchor=(1.02, .5))
    fig.savefig(f'plots/REP_RATE.tiff',bbox_inches='tight')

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
    rep_rate_2k_fluences, rep_rate_2k_mean, rep_rate_2k_sd = get_mean_and_max_and_min(rep_rate_2k)
    rep_rate_20k_fluences, rep_rate_20k_mean, rep_rate_20k_sd = get_mean_and_max_and_min(rep_rate_20k)
    rep_rate_200k_fluences, rep_rate_200k_mean, rep_rate_200k_sd = get_mean_and_max_and_min(rep_rate_200k)
    fig, ax = plt.subplots()
    ax.plot(rep_rate_2k_fluences,rep_rate_2k_mean,linestyle='-',marker='o', label='2 kHz')
    ax.plot(rep_rate_20k_fluences,rep_rate_20k_mean,linestyle='-',marker='s', label='20 kHz')
    ax.plot(rep_rate_200k_fluences,rep_rate_200k_mean,linestyle='-',marker='^', label='200 kHz')
    ax.set_yscale("log")
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.15), ncol = 2, frameon=False)
    fig.savefig(f'plots/REP_RATE2.tiff')

def polarization(treatments,limits_of_detection):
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
    Linear_5k_fluences, Linear_5k_mean, Linear_5k_sd = get_mean_and_max_and_min(Linear_5k)
    Linear_10k_fluences, Linear_10k_mean, Linear_10k_sd = get_mean_and_max_and_min(Linear_10k)
    Circular_10k_fluences, Circular_10k_mean, Circular_10k_sd = get_mean_and_max_and_min(Circular_10k)
    Linear_5kx2_fluences, Linear_5kx2_mean, Linear_5kx2_sd = get_mean_and_max_and_min(Linear_5kx2)
    Liner_5k_rot_5k_fluences, Liner_5k_rot_5k_mean, Liner_5k_rot_5k_sd = get_mean_and_max_and_min(Liner_5k_rot_5k)

    fig, ax = plt.subplots()
    ax.errorbar(Linear_5k_fluences,Linear_5k_mean,Linear_5k_sd,linestyle='-',marker='^', label='Pulse Count 5,000, Linear', capsize=3)
    ax.errorbar(Linear_10k_fluences,Linear_10k_mean,Linear_10k_sd,linestyle='-',marker='p', label='Pulse Count 10,000, Linear', capsize=3)
    ax.errorbar(Linear_5kx2_fluences,Linear_5kx2_mean,Linear_5kx2_sd,linestyle='-',marker='s', label='Pulse Count 5,000 x2, Linear', capsize=3)
    ax.errorbar(Liner_5k_rot_5k_fluences,Liner_5k_rot_5k_mean,Liner_5k_rot_5k_sd,linestyle='-',marker='s', label='Pulse Count 5,000, rotated, 5,000, Linear', capsize=3,markerfacecolor='none')
    ax.errorbar(Circular_10k_fluences,Circular_10k_mean,Circular_10k_sd,linestyle='-',marker='o', label='Pulse Count 10,000, Circular', capsize=3)

    ax.set_yscale("log")
    ax.set_ybound(1e-5,1e-2)
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    ax.legend(loc ='center left', bbox_to_anchor=(1.02, .5))
    fig.savefig(f'plots/POLARIZATION.tiff', bbox_inches='tight')

def mirrorVsLens(treatments,limits_of_detection):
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
                

    mirror_fluences, mirror_mean, mirror_sd = get_mean_and_max_and_min(mirror)
    lens_fluences, lens_mean, lens_sd = get_mean_and_max_and_min(lens)
    mirror_100k_fluences, mirror_100k_mean, mirror_100k_sd = get_mean_and_max_and_min(mirror_100k)
    lens_100k_fluences, lens_100k_mean, lens_100k_sd = get_mean_and_max_and_min(lens_100k)

    fig, ax = plt.subplots()
    ax.errorbar(mirror_fluences,mirror_mean,mirror_sd,linestyle='-',marker='o', label='Parabolic Mirror 10k Pulses',capsize=3)
    ax.errorbar(lens_fluences,lens_mean,lens_sd,linestyle=':',marker='o', label='Lens 10k Pulses',capsize=3,markerfacecolor='none')
    ax.errorbar(mirror_100k_fluences,mirror_100k_mean,mirror_100k_sd,linestyle='-',marker='s', label='Parabolic Mirror 100k Pulses',capsize=3)
    ax.errorbar(lens_100k_fluences,lens_100k_mean,lens_100k_sd,linestyle=':',marker='s', label='Lens 100k Pulses',capsize=3,markerfacecolor='none')
    ax.tick_params(axis='x', rotation=45)
    ax.set_yscale("log")
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.2), ncol = 2, frameon=False)
    fig.savefig(f'plots/MIRROR_VS_LENS.tiff')

def wavelength(treatments,limits_of_detection):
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

    fluences_1030_10k, mean_1030_10k, sd_1030_10k = get_mean_and_max_and_min(UNL_1030_10k)
    fluences_1030_100k, mean_1030_100k, sd_1030_100k = get_mean_and_max_and_min(UNL_1030_100k)

    ax.errorbar(fluences_1030_10k,mean_1030_10k,sd_1030_10k,linestyle='-',marker='o', label='UNL, 1030 nm, Pulse Count 10,000',capsize=3, color = 'orange')
    ax.errorbar(fluences_1030_100k,mean_1030_100k,sd_1030_100k,linestyle='-',marker='s', label='UNL, 1030 nm, Pulse Count 100,000',capsize=3, color = 'orange')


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
    fluences_515_10k, mean_515_10k, sd_515_10k = get_mean_and_max_and_min(UNL_515_10k)
    fluences_515_100k, mean_515_100k, sd_515_100k = get_mean_and_max_and_min(UNL_515_100k)
    fluences_515_1k, mean_515_1k, sd_515_1k = get_mean_and_max_and_min(UNL_515_1k)

    ax.errorbar(fluences_515_10k,mean_515_10k,sd_515_10k,linestyle='-',marker='o', label='UNL 515 nm 10k Pulses',capsize=3, color = 'g')
    ax.errorbar(fluences_515_100k,mean_515_100k,sd_515_100k,linestyle='-',marker='s', label='UNL 515 nm 100k Pulses',capsize=3, color = 'g')
    ax.errorbar(fluences_515_1k,mean_515_1k,sd_515_1k,linestyle='-',marker='^', label='UNL 515 nm 1k Pulses',capsize=3, color = 'g')

    Huntsville_515_8506 = []
    for sample in Huntsville_515:
        if sample[Treatment.PULSE_COUNT.value] == '8506' and sample[Treatment.BURST.value] == '1':
            Huntsville_515_8506.append(sample)
    fluences_515_8506, mean_515_8506, sd_515_8506 = get_mean_and_max_and_min(Huntsville_515_8506)
    ax.errorbar(fluences_515_8506,mean_515_8506,sd_515_8506,linestyle=':',marker='o', label='Huntsville 515 nm 8506 Pulses',capsize=3, color = 'g',markerfacecolor='none')

    Huntsville_257_851 = []
    Huntsville_257_8506 = []
    for sample in Huntsville_257:
        if sample[Treatment.PULSE_COUNT.value] == '851':
            Huntsville_257_851.append(sample)
        elif sample[Treatment.PULSE_COUNT.value] == '8506':
            Huntsville_257_8506.append(sample)
    fluences_257_851, mean_257_851, sd_257_851 = get_mean_and_max_and_min(Huntsville_257_851)
    fluences_257_8506, mean_257_8506, sd_257_8506 = get_mean_and_max_and_min(Huntsville_257_8506)
    ax.errorbar(fluences_257_851,mean_257_851,sd_257_851,linestyle=':',marker='o', label='Huntsville 257 nm 851 Pulses',capsize=3, color = 'b',markerfacecolor='none')
    ax.errorbar(fluences_257_8506,mean_257_8506 ,sd_257_8506,linestyle=':',marker='s', label='Huntsville 257 nm 8506 Pulses',capsize=3, color = 'b',markerfacecolor='none')




    ax.set_yscale("log")
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    box = ax.get_position()
    ax.set_position([box.y0, box.y0 + box.height * 0.2, box.width, box.height * 0.8])
    ax.legend(loc ='upper center', bbox_to_anchor=(.5, -0.2), ncol = 3, frameon=False, fontsize=8)
    ax.tick_params(axis='x', rotation=45)
    fig.savefig(f'plots/WAVELENGTH.tiff')

    fig, ax = plt.subplots()
    ax.errorbar(fluences_515_1k,mean_515_1k,sd_515_1k,linestyle='-',marker='^', label='UNL, 515 nm, Pulse Count 1,000',capsize=3, color = 'g')
    ax.errorbar(fluences_515_10k,mean_515_10k,sd_515_10k,linestyle=':',marker='o', label='UNL, 515 nm, Pulse Count 10,000',capsize=3, color = 'g')
    ax.errorbar(fluences_515_100k,mean_515_100k,sd_515_100k,linestyle='--',marker='s', markerfacecolor='none',label='UNL, 515 nm, Pulse Count 100,000',capsize=3, color = 'g')
    ax.errorbar(fluences_1030_10k,mean_1030_10k,sd_1030_10k,linestyle=':',marker='o', label='UNL, 1030 nm, Pulse Count 10,000',capsize=3, color = '#FF8C00')
    ax.errorbar(fluences_1030_100k,mean_1030_100k,sd_1030_100k,linestyle='--',marker='s', markerfacecolor='none',label='UNL, 1030 nm, Pulse Count 100,000',capsize=3, color = '#FF8C00')


    for limit in limits_of_detection:
        if limit[0] == 'V' and limit[1] == 'Subtilis':
            ax.axhline(1/limit[2],color='r',linestyle='--', label="Limit of Detection")
            break

            
    ax.set_yscale('log')
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    ax.legend(loc='center left', bbox_to_anchor=(1.02,.5),)
    fig.savefig(f'plots/Wavelength_UNL.tiff',bbox_inches='tight')


    fig,ax = plt.subplots()
    ax.errorbar(fluences_257_851,mean_257_851,sd_257_851,linestyle='-',marker='^', label='UAH, 257 nm, Pulse Count 851',capsize=3, color = 'b',)
    ax.errorbar(fluences_257_8506,mean_257_8506 ,sd_257_8506,linestyle=':',marker='o', label='UAH, 257 nm, Pulse Count 8506 ',capsize=3, color = 'b',markerfacecolor='none',elinestyle=':')
    ax.errorbar(fluences_515_8506,mean_515_8506,sd_515_8506,linestyle=':',marker='o', label='UAH, 515 nm, Pulse Count 8506 ',capsize=3, color = 'g',markerfacecolor='none',elinestyle=':')

    for limit in limits_of_detection:
        if limit[0] == 'AC' and limit[1] == 'Subtilis':
            ax.axhline(1/limit[2],color='r',linestyle='--', label="Limit of Detection")
            break
    
                
    ax.set_yscale('log')
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    ax.set_ybound(8e-7,1e-3)
    ax.legend(loc='center left', bbox_to_anchor=(1.02,.5),)
    fig.savefig(f'plots/Wavelength_UAH.tiff',bbox_inches='tight')

def MHZ_burst(treatments,limits_of_detection):
    burst_2 = []
    burst_3 = []
    burst_4 = []
    burst_1 = []
    for treatment in treatments:
        if treatment[Treatment.SET.value] == 'Y' and treatment[Treatment.WAVELENGTH.value] == '1030':
            if treatment[Treatment.BURST.value] == '2':
                burst_2.append(treatment)
            elif treatment[Treatment.BURST.value] == '3':
                burst_3.append(treatment)
            elif treatment[Treatment.BURST.value] == '4':
                burst_4.append(treatment)
        if treatment[Treatment.SET.value] == 'S' and treatment[Treatment.PULSE_COUNT.value] == '10000':
            burst_1.append(treatment)

        
    
    
    fluences_1, mean_1, sd_1 = get_mean_and_max_and_min(burst_1)
    fluences_2, mean_2, sd_2 = get_mean_and_max_and_min(burst_2)
    fluences_3, mean_3, sd_3 = get_mean_and_max_and_min(burst_3)
    fluences_4, mean_4, sd_4 = get_mean_and_max_and_min(burst_4)

    fig, ax = plt.subplots()
    ax.errorbar(fluences_1,mean_1,sd_1,linestyle='--',marker='d', label='1 Pulses per Burst',capsize=3,markerfacecolor='none')
    ax.errorbar(fluences_2,mean_2,sd_2,linestyle='-',marker='o', label='2 Pulses per Burst',capsize=3)
    ax.errorbar(fluences_3,mean_3,sd_3,linestyle='-',marker='s', label='3 Pulses per Burst',capsize=3)
    ax.errorbar(fluences_4,mean_4,sd_4,linestyle='-',marker='^', label='4 Pulses per Burst',capsize=3)

    ax.set_yscale('log')
    ax.set_xlabel(r'Peak Fluence (J/cm$^2$)')
    ax.set_ylabel('Survival Fraction')
    ax.set_ybound(1e-2,10)
    ax.legend(loc='center left', bbox_to_anchor=(1.02,.5),)
    fig.savefig(f'plots/MHZ_burst.tiff',bbox_inches='tight')