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
        self.initial_conditions = [5.0, 0.0]

        #coeff dans A
        self.matriceA = np.array([
                                    [-(const_transfert_comp1_vers_comp2 + const_elimination_comp1), const_transfert_comp2_vers_comp1],
                                    [ const_transfert_comp1_vers_comp2,                           -const_transfert_comp2_vers_comp1 ]
                                ])

        self.update_matrice()



    def update_matrice(self):
        self.matriceA = np.array([
            [-(self.const_transfert_comp1_vers_comp2 + self.const_elimination_comp1), 
            self.const_transfert_comp2_vers_comp1],
            [ self.const_transfert_comp1_vers_comp2, 
            -self.const_transfert_comp2_vers_comp1 ]
        ])


        
    def get_matriceA(self):
        return self.matriceA

    def get_matrix(self):
        return self.matriceA

    def get_initial_conditions(self):
        return self.initial_conditions

    def set_initial_conditions(self, initial_conditions):
        self.initial_conditions = list(initial_conditions)


    def get_const_transfert_comp1_vers_comp2(self):
        return self.const_transfert_comp1_vers_comp2
    
    def get_const_transfert_comp2_vers_comp1(self):
        return self.const_transfert_comp2_vers_comp1
    
    def get_const_elimination_comp1(self):
        return self.const_elimination_comp1
    

    # -------- SETTERS POUR MODIF LES DONNEES--------------------

    def set_const_transfert_comp1_vers_comp2(self, new_value):
        self.const_transfert_comp1_vers_comp2 = new_value
        self.update_matrice()

    def set_const_transfert_comp2_vers_comp1(self, new_value):
        self.const_transfert_comp2_vers_comp1 = new_value
        self.update_matrice()

    def set_const_elimination_comp1(self, new_value):
        self.const_elimination_comp1 = new_value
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

    
    