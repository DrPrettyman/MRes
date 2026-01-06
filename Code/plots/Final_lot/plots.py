#!/usr/bin/env python3
from math import *
import numpy as np
import matplotlib.pyplot as plt



def LoadPMAdats(n):
    return np.loadtxt('PMA'+str(n)+'.dat')
def Loaddats(s, n):
    return np.loadtxt(s+str(n)+'.dat')
    

def plotNiterations(Dat1,label1, save_option='', save = False):
    # Plot Number of Iterations over Number of outer iterations:
    #plt.semilogy(np.arange(1,len(Dat1[:,-1])+1), Dat1[:,-1], label = label1)
    plt.plot(np.arange(1,len(Dat1[:,-1])+1), Dat1[:,-1], label = label1)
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


def plotCPU_Time():
    NameTable = ['FP','PMA']
    Data = np.loadtxt('times.dat')
    FP_time = Data[Data[:,0]==0][:,2:]
    PMA_time = Data[Data[:,0]==1][:,1:]
    PMA_time01 = PMA_time[PMA_time[:,0]==0.1][:,1:]
    PMA_time04 = PMA_time[PMA_time[:,0]==0.4][:,1:]
    PMA_time08 = PMA_time[PMA_time[:,0]==0.8][:,1:]
    PMA_time16 = PMA_time[PMA_time[:,0]==1.6][:,1:]
    
    
    # The AL method took 1.63 seconds
    plt.plot([0,5],[1.63,1.63], '--k', label = 'AL')
    # FP
    plt.plot(FP_time[:,0], FP_time[:,1], '-k', marker ='^', label = 'FP')
    # PMAs
    plt.plot(PMA_time01[:,0], PMA_time01[:,1], marker ='o', label = 'PMA ($\epsilon =10$)')
    plt.plot(PMA_time04[:,0], PMA_time04[:,1], marker ='o', label = 'PMA ($\epsilon =2.5$)')
    plt.plot(PMA_time08[:,0], PMA_time08[:,1], marker ='o', label = 'PMA ($\epsilon =1.25$)')
    plt.plot(PMA_time16[:,0], PMA_time16[:,1], marker ='o', label = 'PMA ($\epsilon =0.625$)')
    # Smoothed monitor function
    plt.plot([0.21, 0.22, 0.25, 0.3, 0.5],[1.8, 1.89, 2.17, 2.5, 3.97], marker ='d', label = 'PMA ($\epsilon =10$) -smoothed')
    plt.plot([0.81, 0.85, 1, 2],[1.72,1.77,2.09, 3.97], marker ='d', label = 'PMA ($\epsilon =2.5$) -smoothed')

    # All the different PMA's
    plt.plot(PMA_time[:,1]/PMA_time[:,0], PMA_time[:,2], '*', color = 'y', label='PMA - adjusted')
    plt.legend(bbox_to_anchor=(1.05, 1), loc=2, borderaxespad=0.)
    plt.xlim(0,5)
    plt.xlabel('gamma')
    plt.ylabel('CPU Time (seconds)')
    plt.savefig('python/CPUTime.pdf', bbox_inches='tight')
    plt.show()
    
def plotCPU_Time_pres():
    NameTable = ['FP','PMA']
    Data = np.loadtxt('times.dat')
    FP_time = Data[Data[:,0]==0][:,2:]
    PMA_time = Data[Data[:,0]==1][:,1:]
    PMA_time01 = PMA_time[PMA_time[:,0]==0.1][:,1:]
    PMA_time04 = PMA_time[PMA_time[:,0]==0.4][:,1:]
    PMA_time08 = PMA_time[PMA_time[:,0]==0.8][:,1:]
    PMA_time16 = PMA_time[PMA_time[:,0]==1.6][:,1:]

    # FP
    plt.plot(FP_time[:,0], FP_time[:,1], '-k', marker ='^', label = 'FP')
    # PMAs
    plt.plot(PMA_time01[:,0], PMA_time01[:,1], marker ='o', label = 'PMA ($\epsilon =10$)')
    plt.plot(PMA_time04[:,0], PMA_time04[:,1], marker ='o', label = 'PMA ($\epsilon =2.5$)')
    plt.plot(PMA_time08[:,0], PMA_time08[:,1], marker ='o', label = 'PMA ($\epsilon =1.25$)')
    plt.plot(PMA_time16[:,0], PMA_time16[:,1], marker ='o', label = 'PMA ($\epsilon =0.625$)')
    
    # All the different PMA's
    plt.plot(PMA_time[:,1]/PMA_time[:,0], PMA_time[:,2], '*', color = 'y', label='PMA - adjusted')
    plt.legend(bbox_to_anchor=(1.05, 1), loc=2, borderaxespad=0.)
    plt.xlim(0,5)
    plt.xlabel('gamma')
    plt.ylabel('CPU Time (seconds)')
    plt.savefig('python/CPUTime_forpres.pdf', bbox_inches='tight')
    plt.show()

def plotCPU_Time_2():
    Data = np.loadtxt('times.dat')
    #print Data
    FP_time = Data[Data[:,0]==0][:,2:]
    d = Data[Data[:,0]==1][:,1:]
    plt.plot(FP_time[:,0], FP_time[:,1], marker ='o', label = 'FP')
    plt.plot(d[:,1]/d[:,0], d[:,2], 'o', label='PMA')
        # The AL method took 1.63 seconds
    plt.plot([0.03,5.97],[1.63,1.63], '--k', marker ='o')
    plt.legend(loc = 4)
    plt.xlabel('gamma/$\delta t$')
    plt.ylabel('CPU Time (seconds)')
    plt.savefig('python/CPUTime3.pdf')
    plt.show()

plotCPU_Time_pres()
plotCPU_Time_2()
#plotStatsAboutTimeGammaDt()
#compare_experimentD()


# ***************** Smoothed on the Ring ****************************************
#
DataSmooth1 = np.loadtxt('Ring/PMA_smooth_dt04/gamma=085/MAconvergence.dat')
DataSmooth2 = np.loadtxt('Ring/PMA_smooth_dt01/gamma=021/MAconvergence.dat')

plotResiduals(DataSmooth1 , '1')
plotResiduals(DataSmooth2 , '2')
plt.show()
plotTotalEquiDist(DataSmooth1 , '1')
plotTotalEquiDist(DataSmooth2 , '2')
plt.show()

# ************************** RING monitor Function *******************************************
#
#DataR_FP1 is the data for the FP code with gamma = 1
DataR_FP1 = np.loadtxt('Ring/FP_gamma=1/MAconvergence.dat')
#DataR_FP2 is the data for the FP code with gamma = 0.85
DataR_FP2 = np.loadtxt('Ring/FP_gamma=085/MAconvergence.dat')
#DataR_PMA1 is the data for the PMA code with gamma = 0.9 and dt = 0.4
DataR_PMA1 = np.loadtxt('Ring/PMA_dt=04/MAconvergence.dat')
#DataR_PMA2 is the data for the PMA code with gamma = 2.25 and dt = 1
DataR_PMA2 = np.loadtxt('Ring/PMA_dt=1/MAconvergence.dat')
#DataR_AL is the data for the AL code "hilary version"
DataR_AL = np.loadtxt('Ring/AL_hilary/MAconvergence.dat')

# ************************** BELL monitor Function *******************************************
#
#DataB_FP1 is the data for the FP code with gamma = 1
DataB_FP1 = np.loadtxt('Bell/FP_gamma=1/MAconvergence.dat')
#DataB_FP2 is the data for the FP code with gamma = 1.5
DataB_FP2 = np.loadtxt('Bell/FP_gamma=15/MAconvergence.dat')
#DataB_FP3 is the data for the FP code with gamma = 2.5
DataB_FP3 = np.loadtxt('Bell/FP_gamma=25/MAconvergence.dat')
#DataB_PMA1 is the data for the PMA code with gamma = 1.2 and dt = 0.4
DataB_PMA1 = np.loadtxt('Bell/PMA_dt=04/MAconvergence.dat')
#DataB_PMA2 is the data for the PMA code with gamma = 3 and dt = 1
DataB_PMA2 = np.loadtxt('Bell/PMA_dt=1/MAconvergence.dat')
#DataB_AL is the data for the AL code "hilary version"
DataB_AL = np.loadtxt('Bell/AL_hilary/MAconvergence.dat')



# ************************* Plot the Residuals RING ***********************************************

plotResiduals(DataR_FP1 , 'FP')
plotResiduals(DataR_FP2 , 'FP ($\gamma = 0.85$)')
plotResiduals(DataR_PMA2, 'PMA ($\gamma = 2.25$)')
plotResiduals(DataR_PMA1, 'PMA ($dt=0.4$, $\gamma=0.9$)')
plotResiduals(DataR_AL,'AL', save = True, save_option='_ring')
plt.show()

# ************************* Plot the Residuals BELL ***********************************************

plotResiduals(DataB_FP1 , 'FP')
#plotResiduals(DataB_FP2 , 'FP ($\gamma = 1.5$)')
plotResiduals(DataB_FP3 , 'FP ($\gamma = 2.5$)')
plotResiduals(DataB_PMA2, 'PMA ($\gamma = 3$)')
plotResiduals(DataB_PMA1, 'PMA ($dt=0.4$, $\gamma=1.2$)')
plotResiduals(DataB_AL,'AL', save = True, save_option='_bell')
plt.show()

# ************************* Plot the Total Equidistribution RING ***********************************************

plotTotalEquiDist(DataR_FP1 , 'FP')
plotTotalEquiDist(DataR_FP2 , 'FP ($\gamma = 0.85$)')
plotTotalEquiDist(DataR_PMA2, 'PMA ($\gamma = 2.25$)')
plotTotalEquiDist(DataR_PMA1, 'PMA ($dt=0.4$, $\gamma=0.9$)')
plotTotalEquiDist(DataR_AL,'AL', save = True, save_option='_ring')
plt.show()

# ************************* Plot the Total Equidistribution BELL ***********************************************

plotTotalEquiDist(DataB_FP1 , 'FP')
#plotTotalEquiDist(DataB_FP2 , 'FP ($\gamma = 1.5$)')
plotTotalEquiDist(DataB_FP3 , 'FP ($\gamma = 2.5$)')
plotTotalEquiDist(DataB_PMA2, 'PMA ($\gamma = 3$)')
plotTotalEquiDist(DataB_PMA1, 'PMA ($dt=0.4$, $\gamma=1.2$)')
plotTotalEquiDist(DataB_AL,'AL', save = True, save_option='_bell')
plt.show()

# ************************* Plot the number of itterations RING ***********************************************

plotNiterations(DataR_FP1 , 'FP')
plotNiterations(DataR_FP2 , 'FP ($\gamma = 0.85$)')
plotNiterations(DataR_PMA2, 'PMA ($\gamma = 2.25$)')
plotNiterations(DataR_PMA1, 'PMA ($dt=0.4$, $\gamma=0.9$)')
plotNiterations(DataR_AL,'AL', save = True, save_option='_ring')
plt.show()

# ************************* Plot the number of itterations BELL ***********************************************

plotNiterations(DataB_FP1 , 'FP')
#plotNiterations(DataB_FP2 , 'FP ($\gamma = 1.5$)')
plotNiterations(DataB_FP3 , 'FP ($\gamma = 2.5$)')
plotNiterations(DataB_PMA2, 'PMA ($\gamma = 3$)')
plotNiterations(DataB_PMA1, 'PMA ($dt=0.4$, $\gamma=1.2$)')
plotNiterations(DataB_AL,'AL', save = True, save_option='_bell')
plt.show()

## number of itterations!!!!!!!
#plotNiterations(DataFP,'Fixed Point')
#plotNiterations(DataPMA1, 'PMA: dt=0.1')
#plotNiterations(DataPMA2, 'PMA: dt=0.4')
#plotNiterations(DataPMA3,'PMA: dt=0.8')
#plotNiterations(DataPMA4, 'PMA: dt=1.6', save = True, save_option='_aaa')
#plt.show()


