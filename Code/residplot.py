#!/usr/bin/env python3
from math import *
import numpy as np
import matplotlib.pyplot as plt



def LoadPMAdats(n):
    return np.loadtxt('PMA'+str(n)+'.dat')
def Loaddats(s, n):
    return np.loadtxt(s+str(n)+'.dat')
    


def plotNiterationsPC():
    # Plot Number of Iterations over percentage of total time:
    plt.semilogy(np.linspace(0,100, len(DataFP[:,-1])), DataFP[:,-1], label = 'Fixed Point')
    plt.semilogy(np.linspace(0,100, len(DataPMA[:,-1])), DataPMA[:,-1], label = 'PMA')
    plt.xlabel('Percentage of total running time')
    plt.ylabel('Number of Iterations')
    plt.legend()
    plt.savefig('python/iterationsPC.pdf')

def plotNiterations(Dat1,label1, save_option='', save = False):
    # Plot Number of Iterations over Number of outer iterations:
    plt.semilogy(np.arange(1,len(Dat1[:,-1])+1), Dat1[:,-1], label = label1)
    #plt.semilogy(np.arange(1,len(Dat2[:,-1])+1), Dat2[:,-1], label = label2)
    plt.xlabel('Iteration Number')
    plt.ylabel('Number of Iterations')
    plt.legend()
    if save: plt.savefig('python/iterations'+save_option+'.pdf')
    
def plotCumSumNiterations(Dat1,label1, save_option='', save = False):
    # Plot Number of Iterations over Number of outer iterations:
    plt.plot(np.arange(1,len(Dat1[:,-1])+1), np.cumsum(Dat1[:,-1]), label = label1)
    #plt.plot(np.arange(1,len(Dat2[:,-1])+1), np.cumsum(Dat2[:,-1]), label = label2)
    plt.xlabel('Iteration Number')
    plt.ylabel('Number of Iterations')
    plt.legend(loc = 4)
    if save: plt.savefig('python/CumSumIterations'+save_option+'.pdf')

def plotEquiDist(Dat1,label1,Dat2,label2, save_option=''):
    
    a, axarr = plt.subplots(2, sharex=True)
    axarr[0].plot(np.arange(1,len(Dat1[:,5])+1), Dat1[:,5], 'b-', label = label1+' (mean)')
    axarr[0].plot(np.arange(1,len(Dat1[:,6])+1), Dat1[:,6], 'b--', label = label1+' (min & max)')
    axarr[0].plot(np.arange(1,len(Dat1[:,7])+1), Dat1[:,7], 'b--')
    axarr[0].set_ylabel('Equidistribution')
    axarr[0].set_ylim(0,9)
    axarr[0].legend()
    axarr[1].plot(np.arange(1,len(Dat2[:,5])+1), Dat2[:,5], 'g-', label = label2+' (mean)')
    axarr[1].plot(np.arange(1,len(Dat2[:,6])+1), Dat2[:,6], 'g--', label = label2+' (min & max)')
    axarr[1].plot(np.arange(1,len(Dat2[:,7])+1), Dat2[:,7], 'g--')
    axarr[1].set_ylabel('Equidistribution')
    axarr[1].set_ylim(0,9)
    axarr[1].legend()
    axarr[1].set_xlabel('Iteration Number')
    
    #plt.xlabel('Iteration Number')
    #plt.ylabel('Mean Equidistribution')
    #plt.legend()
    plt.xlim(0,70)
    #plt.ylim(0.5,3.5)
    plt.savefig('python/equiDist'+save_option+'.pdf')
    plt.show()
    
def plotResiduals(Dat1,label1, save_option = '', save = False):
    # Plot Equidistribution over total outer iterations:
    plt.semilogy(np.arange(1,len(Dat1[:,-2])+1), Dat1[:,-2], label = label1)
    #plt.semilogy(np.arange(1,len(Dat2[:,-2])+1), Dat2[:,-2], label = label2)
    plt.xlabel('Iteration Number')
    plt.ylabel('Initial Residual')
    plt.legend()
    if save: plt.savefig('python/resids'+save_option+'.pdf')   
    
def plotTotalEquiDist(Dat1,label1, save_option = '', save = False):
    # Plot Equidistribution over total outer iterations:
    plt.semilogy(np.arange(1,len(Dat1[:,-4])+1), Dat1[:,-4], label = label1)
    #plt.semilogy(np.arange(1,len(Dat2[:,-2])+1), Dat2[:,-2], label = label2)
    plt.xlabel('Iteration Number')
    plt.ylabel('Total Equidistribution')
    plt.legend()
    if save: plt.savefig('python/equiDistTot'+save_option+'.pdf')   

def plotRatioMinMax(Dat1,label1, save_option='', save = False):
    # Plot Volume Ratio (min/max)
    plt.plot(np.arange(1,len(Dat1[:,3])+1), Dat1[:,3]/Dat1[:,4], label = label1)
    #plt.plot(np.arange(1,len(Dat2[:,3])+1), Dat2[:,3]/Dat2[:,4], label = label2)
    plt.xlabel('Iteration Number')
    plt.ylabel('Volume Ratio (min/max)')
    plt.legend()
    plt.ylim(0,0.9)
    plt.xlim(0,30)
    if save: plt.savefig('python/NoLogRatiosMinMax'+save_option+'.pdf')
    
def plotRatioMaxMin():
    # Plot Volume Ratio (max/min)
    plt.plot(np.arange(1,len(DataFP[:,3])+1), DataFP[:,4]/DataFP[:,3], label = 'Fixed Point')
    plt.plot(np.arange(1,len(DataPMA[:,3])+1), DataPMA[:,4]/DataPMA[:,3], label = 'PMA')
    plt.xlabel('Iteration Number')
    plt.ylabel('Volume Ratio (max/min)')
    plt.legend()
    #plt.ylim(0,10)
    
    plt.savefig('python/ratiosMaxMin.pdf')

def plotCPU_Time_2():
    NameTable = ['FP','PMA']
    Data = np.loadtxt('experiment/times.dat')
    #print Data
    for name in [0,1]:
        d = Data[Data[:,0]==name][:,1:]
        plt.plot(d[:,1]/d[:,0], d[:,2], label=NameTable[name])
    plt.legend(loc = 2)
    plt.xlabel('gamma/dt')
    plt.ylabel('CPU Time')
    plt.savefig('python/CPUTime2')
    plt.show()

def plotCPU_Time_3():
    NameTable = ['FP','PMA','A','B','C','D','E','F','G','H','I','J']
    Data = np.loadtxt('experiment/times.dat')
    #print Data
    for name in [0,1,2,3,4,5,6,7]:
        d = Data[Data[:,0]==name][:,1:]
        plt.plot(d[:,1]/d[:,0], d[:,2], 'o', label=NameTable[name])
    plt.legend(loc = 2)
    plt.xlabel('gamma/dt')
    plt.ylabel('CPU Time')
    plt.savefig('python/CPUTime3')
    plt.show()
    

def plotStatsAboutTimeGammaDt():
    # [dt, gamma, CPU_time]
    CPU_Ts = [[0.1, 0.23, 2.68],\
        [0.2, 0.442, 2.53],\
        [0.4, 0.882, 2.5],\
        [0.6, 1.321, 2.5],\
        [0.8, 1.78, 2.51],\
        [1.0, 2.20, 2.50],\
        [1.6, 3.52, 2.46],\
        [3.2, 7.04, 2.47]]
    print [CPU_Ts[i][1]/CPU_Ts[i][0] for i in range(len(CPU_Ts))]
    
    plt.plot([CPU_Ts[i][1] for i in range(len(CPU_Ts))], [CPU_Ts[i][2] for i in range(len(CPU_Ts))], marker='o')
    plt.xlabel('gamma (approx. 2.2 * dt)')
    plt.ylabel('CPU Time')
    plt.ylim(2,3)
    plt.savefig('gammaTime.pdf')
    plt.show()
    
    plt.plot([CPU_Ts[i][0] for i in range(len(CPU_Ts))], [CPU_Ts[i][1] for i in range(len(CPU_Ts))], marker='o')
    plt.xlabel('dt (s)')
    plt.ylabel('gamma')
    plt.savefig('python/dtGamma.pdf')
    plt.show()

def compare_experimentD():
    ExD1 = np.loadtxt('experiment/Experiment_D/dt0p4_gamma0p9/MAconvergence.dat')
    ExD2 = np.loadtxt('experiment/Experiment_D/dt1_gamma2p25/MAconvergence.dat')
    
    plotNiterations(ExD1,'$dt=0.4$ $\gamma=0.9$')
    plotNiterations(ExD2,'$dt=1$ $\gamma=2.25$', save = True, save_option='D_comparisson')
    plt.show()
    
    plotResiduals(ExD1,'$dt=0.4$ $\gamma=0.9$')
    plotResiduals(ExD2,'$dt=1$ $\gamma=2.25$', save = True, save_option='D_comparisson')
    plt.show()

plotCPU_Time_2()
#plotStatsAboutTimeGammaDt()
#compare_experimentD()

#DataFP is the data for the MongeAmpere2D.C code with boostLaplacian = 0.9
DataFP = Loaddats('first_experiments/FP', 6)
#DataPMA1 is the data for the PMA2D.C with dt = 0.1 and gamma = 0.23
DataPMA1 = Loaddats('first_experiments/PMA01_', 1) 
#DataPMA2 is the data for the PMA2D.C with dt = 0.4 and gamma = 0.9
DataPMA2 = Loaddats('first_experiments/PMA04_', 1) 
#DataPMA3 is the data for the PMA2D.C with dt = 0.8 and gamma = 1.8
DataPMA3 = Loaddats('first_experiments/PMA08_', 1) 
#DataPMA4 is the data for the PMA2D.C with dt = 1.6 and gamma = 3.52
DataPMA4 = Loaddats('first_experiments/PMA16_', 1)
#DataA1 is data for experimant A (fastest) 
DataA1 = np.loadtxt('experiment/Experiment_A/A_boost_1p8/MAconvergence.dat')
#DataB1 is data for experimant B (fastest) 
DataB1 = np.loadtxt('experiment/Experiment_B/gamma_0p8/MAconvergence.dat')
#DataD1 is data for experimant D (fastest) 
DataD1 = np.loadtxt('experiment/Experiment_D/dt1_gamma2p2/MAconvergence.dat')
#DataE1 is data for experimant E (fastest) 
DataE1 = np.loadtxt('experiment/Experiment_E/dt1_gamma_5/MAconvergence.dat')
#DataF1 is data for experimant F (fastest) 
DataF1 = np.loadtxt('experiment/Experiment_F/gamma_5/MAconvergence.dat')
#DataAL1 is data for experimant AL1 
DataAL1 = np.loadtxt('experiment/AL1/MAconvergence.dat')
#DataAL2 is data for experimant AL2 
DataAL2 = np.loadtxt('experiment/AL2/MAconvergence.dat')
#DataFPT is data for the FP method with the Tanh Monitor function and gamma = 1.84
DataFPT = np.loadtxt('Tanh/FP/MAconvergence.dat')
#DataFPALT is data for the FP_AL method with the Tanh Monitor function and gamma = 5.2
DataFPALT = np.loadtxt('Tanh/FP_AL/MAconvergence.dat')
#DataPMAT is data for the PMA method with the Tanh Monitor function and gamma = 3.0
DataPMAT = np.loadtxt('Tanh/PMA/MAconvergence.dat')

plotResiduals(DataFPT, 'FP')
plotResiduals(DataPMAT, 'PMA')
plotResiduals(DataFPALT,'FP alt', save = True, save_option='_alternate_linerisations_tanh')
plt.show()


#plotTotalEquiDist(np.loadtxt('Tanh/FP_0/MAconvergence.dat'), 'FP_0')
#plotTotalEquiDist(np.loadtxt('Tanh/PMA_0/MAconvergence.dat'), 'PMA_0')
#plotTotalEquiDist(np.loadtxt('Tanh/FP_AL_0/MAconvergence.dat'), 'ALT_0')
plotTotalEquiDist(DataFPT, 'FP')
plotTotalEquiDist(DataPMAT, 'PMA')
plotTotalEquiDist(DataFPALT,'FP alt', save = True, save_option='_alternate_linerisations_tanh')
plt.show()

plotResiduals(DataAL1,'AL 1')
plotResiduals(DataFP,'Fixed Point')
plotResiduals(DataPMA2, 'PMA')
plotResiduals(DataAL2,'AL 2', save = True, save_option='_alternate_linerisations')
plt.show()

plotResiduals(DataFP,'Fixed Point')
plotResiduals(DataPMA2, 'PMA')
plotResiduals(DataA1, 'Exp A')
plotResiduals(DataB1, 'Exp B')
plotResiduals(DataD1, 'Exp D')
plotResiduals(DataE1, 'Exp E')
plotResiduals(DataF1, 'Exp F', save=True, save_option='Experiments')
plt.show()

## number of itterations!!!!!!!
#plotNiterations(DataFP,'Fixed Point')
#plotNiterations(DataPMA1, 'PMA: dt=0.1')
#plotNiterations(DataPMA2, 'PMA: dt=0.4')
#plotNiterations(DataPMA3,'PMA: dt=0.8')
#plotNiterations(DataPMA4, 'PMA: dt=1.6', save = True, save_option='_aaa')
#plt.show()

## Min/Max ratios!!!!!!
#plotRatioMinMax(DataFP,'Fixed Point')
#plotRatioMinMax(DataPMA1, 'PMA: dt=0.1')
#plotRatioMinMax(DataPMA2, 'PMA: dt=0.4')
#plotRatioMinMax(DataPMA3,'PMA: dt=0.8')
#plotRatioMinMax(DataPMA4, 'PMA: dt=1.6', save=True, save_option='_aaa')
#plt.show()

#plotRatioMaxMin()
#plt.show()

#plotCumSumNiterations()
#plt.show()

plotEquiDist(DataFP,'Fixed Point', DataPMA2, 'PMA: dt=0.4', save_option='_aaa')
plotEquiDist(DataPMA2, 'PMA: dt=0.4', DataPMA4, 'PMA: dt=1.6', save_option='_aaa')

#plotResiduals(DataFP,'Fixed Point')
#plotResiduals(DataPMA1, 'PMA: dt=0.1')
#plotResiduals(DataPMA2, 'PMA: dt=0.4')
#plotResiduals(DataPMA3,'PMA: dt=0.8')
#plotResiduals(DataPMA4, 'PMA: dt=1.6', save=True, save_option='_aaa')
#plt.show()
