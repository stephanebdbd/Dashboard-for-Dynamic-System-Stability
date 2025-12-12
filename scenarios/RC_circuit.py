import numpy as np
import matplotlib.pyplot as plt
from linear_system import LinearSystem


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
        self.c1 = c1
        self.c2 = c2
        self.point_eq_stability = None
        self.LS = LinearSystem([
                                    [-(1 / (self.r1 * self.c1) + 1 / (self.r_couplage * self.c1)), 1 / (self.r_couplage * self.c1)],
                                    [1 / (self.r_couplage * self.c2), -(1 / (self.r2 * self.c2) + 1 / (self.r_couplage * self.c2))]
                                ],
                                [1.0, 1.0]
                                )

    def set_initial_conditions(self, initial_conditions):
        self.LS.edit_initial_conditions(list(initial_conditions))

    def get_r1(self):
        return self.r1
    
    def get_r2(self):
        return self.r2 
    
    def get_r_couplage(self):
        return self.r_couplage
    
    def get_c1(self):
        return self.c1
    
    def get_c2(self):
        return self.c2 
    
    def get_matrix(self):
        return self.LS.get_matrix()
    
    def get_initial_conditions(self):
        return self.LS.get_initial_conditions()
    
    def getValeurs_propres(self):
        return self.LS.getValeurs_propres()
    
#  ---------- SETTERS ET MISE A JOUR DES COMPOSANTES DES MATRICES
    
    def set_r1(self, new_value: float):
        self.r1 = new_value
        self.update_matrix()
    
    def set_r2(self, new_value: float):
        self.r2= new_value
        self.update_matrix()

    def set_r_couplage(self, new_value: float):
        self.r_couplage= new_value
        self.update_matrix()

    def set_c1(self, new_value: float):
        self.c1= new_value
        self.update_matrix()

    def set_c2(self, new_value: float):
        self.c2 = new_value
        self.update_matrix()

    def update_matrix(self):
        self.LS.update_matrix([
                                    [-(1 / (self.r1 * self.c1) + 1 / (self.r_couplage * self.c1)), 1 / (self.r_couplage * self.c1)],
                                    [1 / (self.r_couplage * self.c2), -(1 / (self.r2 * self.c2) + 1 / (self.r_couplage * self.c2))]
                                ])


    #------------- Calcul des propriétés des matrices ---------------

    # pour verif  statbilité du systeme
    def get_stability(self):
        trace, det = self.LS.getTrace(), self.LS.getDeterminant()
        return "STABLE" if trace < 0 and det > 0 else "INSTABLE"
    
    #pour verif stabilite du point d'EQui
    def get_PointEquilibre_stability(self):
        lambda_1 , lambda_2 = self.LS.getValeurs_propres()  #clacul val propre
        if lambda_1 < 0  and lambda_2 < 0:
            self.point_eq_stability = "NOEUD STABLE"
        elif lambda_1 > 0  and lambda_2 > 0:
            self.point_eq_stability = "NOEUD INSTABLE"
        elif (lambda_1 * lambda_2) < 0:                          # point de selle si val propres de signes opposés
            self.point_eq_stability = "INSTABLE -> POINT SELLE"
        else:
            self.point_eq_stability = "CAS PARTICULIER"
        return self.point_eq_stability

    #RESOUDRE LE SYSTEME LINEAIRE SUR BASE DES COND INIT [1,1]
    def solve_linear_system(self):
        return self.LS.get_solution()
    
    def showData(self):
        print("matrice:", self.LS.get_matrix())
        print(' ')
        print("trace:", self.LS.getTrace())
        print(' ')
        print("det:", self.LS.getDeterminant())
        print('')
        print('spectre:', self.LS.getValeurs_propres())
        print('')
        print('vect propre:', self.LS.getVecteurs_propres())
        print('')
        print('stability:', self.get_stability())
        print('')
        print("point d'eq stability:", self.get_PointEquilibre_stability() )
            

if __name__ == "__main__":
    r1 = float(input("entrez valeur resistance 1:  "))
    r2 = float(input("entrez valeur resistance 2:  ")) 
    r_couplage = float(input("entrez valeur resistance de couplage:  "))    
    c1 = float(input("entrez valeur condasateur :  "))  
    c2 = float(input("entrez valeur condenstateur 2:  "))

    circuitRc = CircuitRC(r1, r2, r_couplage, c1, c2)

    circuitRc.showData()
    
    #voir solutions analytique
    sol = circuitRc.solve_linear_system()
    for eq in sol:
        print(eq)