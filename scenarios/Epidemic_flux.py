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

        self.initial_conditions = [1.0, 1.0]

        #coeff dans A
        self.matriceA = np.array( [
                            [-disparition_v1, importation_v2_vers_v1],
                            [importation_v1_vers_v2, -disparition_v2]
                        ] )


        self.update_matrice()

    
    def update_matrice(self):
        self.matriceA = np.array([
                    [-self.disparition_v1,  self.importation_v2_vers_v1],
                    [ self.importation_v1_vers_v2, -self.disparition_v2]
                ])


    
    def get_matriceA(self):
        return self.matriceA

    def get_matrix(self):
        return self.matriceA

    def get_initial_conditions(self):
        return self.initial_conditions

    def set_initial_conditions(self, initial_conditions):
        self.initial_conditions = list(initial_conditions)
    
    def get_disparition_v1(self):
        return self.disparition_v1
    
    def get_disparition_v2(self):
        return self.disparition_v2
    
    def get_importation_v2_vers_v1(self):
        return self.importation_v2_vers_v1
    
    def get_importation_v1_vers_v2(self):
        return self.importation_v1_vers_v2

# ------------------ SETTERS  POUR CHANGER LES VALEURS DES COMPOSANTS

    def set_disparition_v1(self, new_value: float):
        self.disparition_v1 = new_value
        self.update_matrice()

    def set_disparition_v2(self, new_value: float):
        self.disparition_v2 = new_value
        self.update_matrice()

    def set_importation_v2_vers_v1(self, new_value: float):
        self.importation_v2_vers_v1 = new_value
        self.update_matrice()

    def set_importation_v1_vers_v2(self, new_value: float):
        self.importation_v1_vers_v2 = new_value
        self.update_matrice()
        



#------------- Calcul des propriétés des matrices ---------------


    def getTrace(self):                           # trace
        self.traceA = np.trace(self.matriceA)
        return self.traceA
    
    def getDeterminant(self):                    #   DEterminant
        self.detA = np.linalg.det(self.matriceA)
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
        
        traceA = np.trace(self.matriceA)
        detA = np.linalg.det(self.matriceA)
        
        if traceA < 0  and detA > 0 :
            return "STABLE"
        
        return "INSTABLE"
    

    #pour verif stabilite du point d'EQui
    def get_PointEquilibre_stability(self):
        self.point_eq_stability = None

        lambda_1 , lambda_2 = np.linalg.eigvals(self.matriceA)    #clacul val propre

        if lambda_1 < 0  and lambda_2 < 0:
            self.point_eq_stability = "NOEUD STABLE"

        elif lambda_1 > 0  and lambda_2 > 0:
            self.point_eq_stability = "NOEUD INSTABLE"

        elif (lambda_1 * lambda_2) < 0: 
            self.point_eq_stability = "INSTABLE -> POINT SELLE"

        return self.point_eq_stability
    


   #RESOUDRE LE SYSTEME LINEAIRE SUR BASE DES COND INIT [1,1]
    def solve_linear_system(self):
        conditions_initiales = [1,1]
        liste_matriceA = self.matriceA.tolist()
        self.LinearSyst = LinearSystem(liste_matriceA , conditions_initiales)

        return self.LinearSyst.get_solution()
            

    
    def showData(self):
       print("matrice:",self.matriceA)
       print(' ')
       print("trace:",self.getTrace())
       print(' ')
       print("det:",self.getDeterminant() )
       print('')
       print('spectre:', self.getValeurs_propres())
       print('')
       print('vect propre:', self.getVecteurs_propres() )
       print('')
       print('stability:', self.get_stability())
       print('')
       print("point d'eq stability:", self.get_PointEquilibre_stability() )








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



       

    


