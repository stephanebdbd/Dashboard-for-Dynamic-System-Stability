import sympy as sp

"""

import sympy as sp

class LinearSystem:
    def __init__(self, A : list[list[float]], initial_conditions : list[float]):
        self.A = sp.Matrix(A)
        self.t = sp.symbols('t')
        self.x1 = sp.Function('x1')(self.t)
        self.x2 = sp.Function('x2')(self.t)
        self.X = sp.Matrix([self.x1, self.x2])
        self.dX_dt = self.X.diff(self.t)
        self.equation = sp.Eq(self.dX_dt, self.A * self.X)
        self.initial_conditions = {self.x1(0): initial_conditions[0], self.x2(0): initial_conditions[1]}
        self.solution = sp.dsolve(self.equation, ics=self.initial_conditions)
    
    def edit_initial_conditions(self, initial_conditions : list[float]):
        self.initial_conditions = {self.x1(0): initial_conditions[0], self.x2(0): initial_conditions[1]}
        self.solution = sp.dsolve(self.equation, ics=self.initial_conditions)

    def get_solution(self):
        return self.solution
    
    def get_matrix(self):
        return self.A
    
    def get_initial_conditions(self):
        return [self.initial_conditions[self.x1(0)], self.initial_conditions[self.x2(0)]]
    

"""


#  version corrigée


class LinearSystem:
    def __init__(self, A : list[list[float]], initial_conditions : list[float]):
        self.A = sp.Matrix(A)
        self.t = sp.symbols('t')
        self.x1 = sp.Function('x1')
        self.x2 = sp.Function('x2')
        self.X = sp.Matrix([self.x1(self.t), self.x2(self.t)])
        self.dX_dt = self.X.diff(self.t)

        # Créer la liste d'équations séparées
        equations = [
            sp.Eq(self.dX_dt[0], (self.A * self.X)[0]),
            sp.Eq(self.dX_dt[1], (self.A * self.X)[1])
        ]
        self.equations = equations

        # Conditions initiales
        self.initial_conditions = {
            self.x1(self.t).subs(self.t, 0): initial_conditions[0],
            self.x2(self.t).subs(self.t, 0): initial_conditions[1]
        }

        # Résolution
        self.solution = sp.dsolve(self.equations, ics=self.initial_conditions)
    
    def edit_initial_conditions(self, initial_conditions : list[float]):
        self.initial_conditions = {
            self.x1(self.t).subs(self.t, 0): initial_conditions[0],
            self.x2(self.t).subs(self.t, 0): initial_conditions[1]
        }
        self.solution = sp.dsolve(self.equations, ics=self.initial_conditions)
    
    def get_solution(self):
        return self.solution




