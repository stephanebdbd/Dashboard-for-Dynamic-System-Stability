import numpy as np
import matplotlib.pyplot as plt
from linear_system import LinearSystem


"""
scenario concret :  -- Epidemiologie: echanges et flux de malades entre ville 1 et ville 2  --

modelisation du flux de malades entre 2 villes connectées  ( flux de malades entre deux villes parce que travail, famille, hobby,..)


syst:   


x'1 =  A x1  +  B x2
x'2 =  C x1  +  D x2



A: taux de disparition de malades dans la ville 1 (x1)   -> parce qu ils partent travailler, voyage, deces, guerison,...
B: taux d'importation des malades dans la ville1  depuis la ville 2 (x2)
c: taux d'importation de nouveaux dans le ville2   depuis la ville 1
D:  taux de disparition de malades dans la ville 2

disparition -> coef negatif
importation -> coef positif ou nul (si pas d'importation)

"""



class EpidemicModel:

    def __init__(self, disparition_v1 , disparition_v2,  importation_v2_vers_v1, importation_v1_vers_v2 ):
        self.disparition_v1 = disparition_v1
        self.disparition_v2 = disparition_v2
        self.importation_v2_vers_v1 = importation_v2_vers_v1
        self.importation_v1_vers_v2 = importation_v1_vers_v2
        self.point_eq_stability = None
        self.LS = LinearSystem([
                                    [-disparition_v1, importation_v2_vers_v1],
                                    [importation_v1_vers_v2, -disparition_v2]
                                ],
                                [1.0, 1.0])

    
    def update_matrix(self, value, index):
        self.LS.update_matrix_value(value, index)

    def set_initial_conditions(self, initial_conditions):
        self.LS.edit_initial_conditionsw(list(initial_conditions))
    
    def get_disparition_v1(self):
        return self.disparition_v1
    
    def get_disparition_v2(self):
        return self.disparition_v2
    
    def get_importation_v2_vers_v1(self):
        return self.importation_v2_vers_v1
    
    def get_importation_v1_vers_v2(self):
        return self.importation_v1_vers_v2
    
    def get_matrix(self):
        return self.LS.get_matrix()
    
    def get_initial_conditions(self):
        return self.LS.get_initial_conditions()
    
    def getValeurs_propres(self):
        return self.LS.getValeurs_propres()

# ------------------ SETTERS  POUR CHANGER LES VALEURS DES COMPOSANTS

    def set_disparition_v1(self, new_value: float):
        self.disparition_v1 = new_value
        self.update_matrix(-new_value, 0)

    def set_disparition_v2(self, new_value: float):
        self.disparition_v2 = new_value
        self.update_matrix(-new_value, 3)

    def set_importation_v2_vers_v1(self, new_value: float):
        self.importation_v2_vers_v1 = new_value
        self.update_matrix(new_value, 1)

    def set_importation_v1_vers_v2(self, new_value: float):
        self.importation_v1_vers_v2 = new_value
        self.update_matrix(new_value, 2)
        self.update_matrix(new_value, 4)
    
    # pour verif  statbilité du systeme
    def get_stability(self):
        trace, det = self.LS.getTrace(), self.LS.getDeterminant()
        return "STABLE" if trace < 0 and det > 0 else "INSTABLE"

    #pour verif stabilite du point d'EQui
    def get_PointEquilibre_stability(self):
        lambda_1 , lambda_2 = self.LS.getValeurs_propres()     #clacul val propre

        if lambda_1 < 0  and lambda_2 < 0:
            self.point_eq_stability = "NOEUD STABLE"

        elif lambda_1 > 0  and lambda_2 > 0:
            self.point_eq_stability = "NOEUD INSTABLE"

        elif (lambda_1 * lambda_2) < 0: 
            self.point_eq_stability = "INSTABLE -> POINT SELLE"

        return self.point_eq_stability
    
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


   #RESOUDRE LE SYSTEME LINEAIRE SUR BASE DES COND INIT [1,1]
    def solve_linear_system(self):
        return self.LS.get_solution()


if __name__ == "__main__":

    disparition_v1 = float(input("disparition ville 1:  "))
    disparition_v2 = float(input("disparition ville 2:  "))
    importation_v2_vers_v1 = float(input("importattion ville2 vers ville 1:  "))
    importation_v1_vers_v2 = float(input("importation ville 1 vers 2:  "))



    ModelEpi = EpidemicModel(disparition_v1, disparition_v2, importation_v2_vers_v1, importation_v1_vers_v2)

    ModelEpi.showData()
    
    #voir solutions analytique
    sol = ModelEpi.solve_linear_system()
    for eq in sol:
        print(eq)