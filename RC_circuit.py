import numpy as np
import matplotlib.pyplot as plt


"""
scenario concret :  -- circuit RC --

Modelisation d'un circuit RC (resistance - condensateur)  composé de deux tensions V(t)


syst:   
v'1     =     ( -1 / (R1 * C1)   -  1 / (Rc C1) )  V1    +   1 / (Rc * C1)  V2

v'2    =       1 / (Rc * C2) V1     +   ( -1 / (R2 * C2)   -  1 / (Rc C2) )  V2 



v1  et v2   les tensions
C1   et C2   les condensateurs de capacités C
R1 R2   resistances
Rc   resistance de couplage

"""


class CircuitRC:

    def __init__(self, r1: float, r2: float, r_couplage: float, c1: float, c2: float):
        
        self.r1 = r1  
        self.r2 = r2
        self.r_couplage = r_couplage
        self.c1 = c2
        self.c2 = c2

        #coeff dans A
        self.matriceA = np.array([ - ( 1 / (r1*c1)  + 1/(r_couplage * c1) ) , 1 /(r_couplage*c1) ],
                                 [1 /(r_couplage*c2), - ( 1 / (r2*c2)  + 1/(r_couplage * c2) )   ])
        

        #les coeffs 
        self.A_00 = self.matriceA[0, 0]
        self.A_01 = self.matriceA[0, 1]
        self.A_10 = self.matriceA[1, 0]
        self.A_11 = self.matriceA[1, 1]

        
    def getTrace(self):                           # trace
        self.traceA = np.trace(self.matriceA)
        return self.traceA
    
    def getDeterminant(self):                    #   DEterminant
        self.detA = np.linalg.det(self.matrice.A)
        return self.detA

    # avoir les valeurs propres sous forme de vecteur -> donc le spectre
    def getValeurs_propres(self): 
        self.valeurs_propres = np.linalg.eigvals(self.matriceA)
        return self.valeurs_propres   
    
    def  getVecteurs_propres(self):
        _,vecteurs_propres = np.linalg.eig(self.matriceA)    #  renvoie valPropre et vectPropre mais je veux seulement recuperer vect propre
        self.vecteurs_propres = vecteurs_propres 
        return self.vecteurs_propres
    

    # pour verif  statbilité du systeme
    def get_stability(self):
        self.stability = "INSTABLE"
        
        if self.traceA < 0  and self.detA > 0 :
            self.stability = "STABLE"
        

        return self.stability
    

    #pour verif stabilite du point d'EQui
    def get_PointEquilibre_stability(self):
        self.point_eq_stability = None

        lambda_1 , lambda_2 = self.valeurs_propres 

        if lambda_1 < 0  and lambda_2 < 0:
            self.point_eq_stability = "NOEUD STABLE"

        elif lambda_1 > 0  and lambda_2 > 0:
            self.point_eq_stability = "NOEUD INSTABLE"

        elif (lambda_1 * lambda_2) > 0: 
            self.point_eq_stability = "INSTABLE -> POINT SELLE"

        return self.point_eq_stability
            




       

    

