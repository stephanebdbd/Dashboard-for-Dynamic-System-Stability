import sympy as sp
import numpy as np

class LinearSystem:
    def __init__(self, A, initial_conditions):
        self.A = sp.Matrix(A)
        self.A_num = np.array(A, dtype=float)
        self.t = sp.symbols('t')
        self.x1 = sp.Function('x1')
        self.x2 = sp.Function('x2')
        self.X = sp.Matrix([self.x1(self.t), self.x2(self.t)])
        self.dX_dt = self.X.diff(self.t)

        # Conditions initiales
        self.initial_conditions = {
            self.x1(self.t).subs(self.t, 0): initial_conditions[0],
            self.x2(self.t).subs(self.t, 0): initial_conditions[1]
        }

        # Initialiser les variables manquantes
        self.solution = None
        self.traceA = None
        self.detA = None
        self.valeurs_propres = None
        self.vecteurs_propres = None
        self.equations = None
        
        # Calculer les propriétés matricielles et résoudre le système
        self.update_equations()
        self.solve_system()     
    
    def update_equations(self):
        self.dX_dt = self.X.diff(self.t)
        self.equations = [
            sp.Eq(self.dX_dt[0], (self.A * self.X)[0]),
            sp.Eq(self.dX_dt[1], (self.A * self.X)[1])
        ]

    def solve_system(self):
        self.solution = sp.dsolve(self.equations, ics=self.initial_conditions)


    def edit_initial_conditions(self, initial_conditions : list[float]):
        self.initial_conditions = {
            self.x1(self.t).subs(self.t, 0): initial_conditions[0],
            self.x2(self.t).subs(self.t, 0): initial_conditions[1]
        }
        self.solve_system()

    def update_matrix(self, new_A):
        self.A = sp.Matrix(new_A)
        self.A_num = np.array(new_A, dtype=float)  # Mise à jour de A_num
        self.update_equations()
        self.solve_system()

    def update_matrix_value(self, value, index: int):
        self.A[index//2, index%2] = value
        self.A_num[index//2, index%2] = value
        self.update_equations()
        self.solve_system()

    def get_solution(self):
        return self.solution

    def getTrace(self):
        return self.A.trace()
    
    def getDeterminant(self):
        return self.A.det()

    def getValeurs_propres(self):
        return np.linalg.eigvals(self.A_num)
    
    def getVecteurs_propres(self):
        return np.linalg.eig(self.A_num)[1]
    
    def get_initial_conditions(self):
        return (self.initial_conditions[self.x1(self.t).subs(self.t, 0)],
                self.initial_conditions[self.x2(self.t).subs(self.t, 0)])
    
    def get_matrix(self):
        return self.A_num