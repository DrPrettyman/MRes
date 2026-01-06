#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt
from math import *
from scipy.integrate import dblquad

def monitor(x,y, m=1):
    if m==1:
        a=0.25
        a1=10
        a2=200
    elif m==2:
        a=0
        a1=50
        a2=100
    elif m==3:
        a=0.0
        a1=100
        a2=300
    elif m==4:
        a=0.0
        a1=2
        a2=1
    R = sqrt(x**2+y**2)
    S = 1/cosh(a2*(R**2-a**2))
    return 1+a1*S**2
    
def contour():
    x = np.linspace(-0.25, 0.25, 100)
    y = np.linspace(-0.25, 0.25, 100)
    
    Z = np.zeros((len(x),len(y)))
    
    for i in range(0, len(x)):
        for j in range(0, len(y)):
            Z[i,j] = monitor(x[i],y[j], m=2)
    
    gradZx = np.zeros_like(Z)
    gradZy = np.zeros_like(Z)
    for i in range(len(x)):
        for j in range(len(y)):
            gradZx[i,j] = (Z[i-1,j]-Z[i,j])/(x[i-1]-x[i])
            gradZy[i,j] = (Z[i,j-1]-Z[i,j])/(y[i-1]-y[i])
            
            
    gradZxx = np.zeros_like(Z)
    gradZxy = np.zeros_like(Z)
    for i in range(len(x)):
        for j in range(len(y)):
            gradZxx[i,j] = (gradZx[i-1,j]-gradZx[i,j])/(x[i-1]-x[i])
            gradZxy[i,j] = (gradZy[i-1,j]-gradZy[i,j])/(x[i-1]-x[i])
    
    #for i in range(len(x)):
    #    for j in range(len(y)):
    #        gradZx[i,j] = (gradZx[i-1,j]+gradZx[i,j])/2
    #        gradZy[i,j] = (gradZy[i,j-1]+gradZy[i,j])/2
            
    levels = np.linspace(0, 55.01, 100)
    
    cs = plt.contourf(x, y, Z, levels=levels)
    plt.colorbar(cs, format="%.1f")
    plt.xlabel('$x$')
    plt.ylabel('$y$')
    
    plt.savefig('contour_plot.pdf')
    plt.show()
    
    
    levels = np.linspace(-8500, 8500, 101)
    cs = plt.contourf(x, y, gradZxy, levels=levels)
    plt.colorbar(cs, format="%.1f")
    plt.xlabel('$x$')
    plt.ylabel('$y$')
    
    
    plt.savefig('contour_plot_Phixy.pdf')
    plt.show()
    
    
    levels = np.linspace(-15000, 15000, 101)
    cs = plt.contourf(x, y, gradZxx, levels=levels)
    plt.colorbar(cs, format="%.1f")
    plt.xlabel('$x$')
    plt.ylabel('$y$')
    
    
    
    plt.savefig('contour_plot_Phixx.pdf')
    plt.show()
    
    
    
    
    
def lineplot():
    x = np.linspace(-0.5, 0.5, 1000)
    
    Z1 = np.zeros((len(x)))
    Z2 = np.zeros((len(x)))
    Z3 = np.zeros((len(x)))
    for i in range(0, len(x)):
        Z1[i] = monitor(x[i],0, m=1)
        Z2[i] = monitor(x[i],0, m=2)
        Z3[i] = monitor(x[i],0, m=3)
    
    plt.figure(figsize=(9,5))

    
    plt.plot(x,Z1, label='Ring')
    plt.plot(x,Z2, label='Bell')
    #plt.plot(x,Z3, label='other')
    plt.xlim(-0.5, 0.5)
    plt.ylim(0,55)
    plt.xlabel('$x$')
    plt.ylabel('Monitor function $M((x,0))$')
    plt.legend()
    plt.savefig('monitorPlot.pdf')
    plt.show()
    
    
def grad(x,y):
    grad = np.zeros_like(y)
    for i in range(0, len(x)-1):
        grad[i] = (y[i+1]-y[i-1])/(x[i+1]-x[i-1])
    return grad
    
    
    
def Fplot():
    x = np.linspace(-0.5, 0.5, 1000)
    
    Z = np.zeros((len(x)))

    for i in range(0, len(x)):
        Z[i] = monitor(x[i],0, m=2)
    gradZ = grad(x,Z)
    gradZ2 = grad(x[:-1], gradZ[:-1])
    plt.plot(x,Z/8)
    plt.plot(x[3:-3],gradZ[3:-3]/100)
    plt.plot(x[3:-3], gradZ2[3:-2]/2000)
    plt.show()
        
     
        
#print dblquad(lambda x, y: monitor(x, y, m=1), 0, 0.5, lambda x: 0, lambda x: 0.5)[0]*4
#print dblquad(lambda x, y: monitor(x, y, m=2), 0, 0.5, lambda x: 0, lambda x: 0.5)[0]*4
#print ""
#print dblquad(lambda x, y: monitor(x, y, m=1), -0.5, 0.5, lambda x: -0.5, lambda x: 0.5)
#print dblquad(lambda x, y: monitor(x, y, m=2), -0.5, 0.5, lambda x: -0.5, lambda x: 0.5)
#f = lambda x, y: monitor(x, y, m=2)
#print dblquad(f, 0, 0.5)

#lineplot()
contour()
Fplot()
