import numpy as np
import matplotlib.pyplot as plt
from linear_system import LinearSystem


"""
scenario concret :  -- Modèle à deux compartiments --

Modelisation de la manière dont la concentration d'un médicament évolue dans le corps après une injection.

2 compartiments:   Sang  et  tissus(exemple Muscle)

sang -> là où le medicam est injecté
tissus -> là où  medicaament est distribué


syst:   
x'1 =  - ( cst_transf_c1_c2 +  cst_elimin_c1) . x1  +  cst_transf_c2_c1 .  x2

x'2 =  cst_transf_c1_c2 . x1  -  cst_transf_c2_c1 . x2

"""



class ModelePharma:
    def __init__(self, const_transfert_comp1_vers_comp2: float, const_transfert_comp2_vers_comp1: float, const_elimination_comp1: float):
        self.const_transfert_comp1_vers_comp2 =  const_transfert_comp1_vers_comp2    #cste transfert compartiment 1 vers 2
        self.const_transfert_comp2_vers_comp1 = const_transfert_comp2_vers_comp1      # 2 vers 1
        self.const_elimination_comp1  = const_elimination_comp1                       #elimination depuis le comp1 (sang)
        self.point_eq_stability = None
        self.LS = LinearSystem([
                                    [-(const_transfert_comp1_vers_comp2 + const_elimination_comp1), const_transfert_comp2_vers_comp1],
                                    [ const_transfert_comp1_vers_comp2,                             -const_transfert_comp2_vers_comp1]
                                ],
                                [5.0, 0.0]
                                )


    def update_matrix(self):
        self.LS.update_matrix([
                                    [-(self.const_transfert_comp1_vers_comp2 + self.const_elimination_comp1), self.const_transfert_comp2_vers_comp1],
                                    [ self.const_transfert_comp1_vers_comp2,                             -self.const_transfert_comp2_vers_comp1]
                                ])


    def get_const_transfert_comp1_vers_comp2(self):
        return self.const_transfert_comp1_vers_comp2
    
    def get_const_transfert_comp2_vers_comp1(self):
        return self.const_transfert_comp2_vers_comp1
    
    def get_const_elimination_comp1(self):
        return self.const_elimination_comp1
    
    def get_matrix(self):
        return self.LS.get_matrix()
    
    def get_initial_conditions(self):
        return self.LS.get_initial_conditions()
    
    def getValeurs_propres(self):
        return self.LS.getValeurs_propres()
    

    # -------- SETTERS POUR MODIF LES DONNEES--------------------

    def set_const_transfert_comp1_vers_comp2(self, new_value):
        self.const_transfert_comp1_vers_comp2 = new_value
        self.update_matrix()

    def set_const_transfert_comp2_vers_comp1(self, new_value):
        self.const_transfert_comp2_vers_comp1 = new_value
        self.update_matrix()

    def set_const_elimination_comp1(self, new_value):
        self.const_elimination_comp1 = new_value
        self.update_matrix()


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

        elif (lambda_1 * lambda_2) < 0: 
            self.point_eq_stability = "INSTABLE -> POINT SELLE"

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

    
if __name__ == '__main__':
    const_transfert_comp1_vers_comp2 = float(input("Entrez taux de transfert Comp1 (sang) -> comp 2 (tissus)  :  "))
    const_transfert_comp2_vers_comp1 = float(input("Entrez taux de transfert Comp2 (sang) -> comp 1 (tissus)  :  "))
    const_elimination_comp1 = float(input("Entrez taux d'elimination depuis comp 1  :  "))


    Model = ModelePharma(const_transfert_comp1_vers_comp2, const_transfert_comp2_vers_comp1, const_elimination_comp1)

    print(Model.showData())

    #voir solutions analytique
    sol = Model.solve_linear_system()
    for eq in sol:
        print(eq)         
    