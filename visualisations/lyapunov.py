import sympy as sp
from ..linear_system import LinearSystem as ls

class LyapunovVisualizer:
    def __init__(self, LS: ls):
        self.x1, self.x2 = sp.symbols('x1 x2')
        self.A = LS.get_matrix()
        self.x = sp.Matrix([self.x1, self.x2])
        self.xdot = sp.Matrix(self.A * self.x)
        self.V, self.Vdot = None, None

    def set_lyapunov_matrix(self, LS: ls):
        self.A = LS.get_matrix()
        self.xdot = sp.Matrix(self.A * self.x)
        self.set_lyapunov_function()

    def set_lyapunov_function(self):
        self.V = (self.a + self.b)*self.x1**2 + self.x1*self.x2 + self.c*self.x2**2
        self.Vdot = self.xdot.T * self.A * self.x + self.x.T * self.A.T * self.xdot
        self.V = sp.simplify(self.V[0])
        self.Vdot = sp.simplify(self.Vdot[0])

    def get_lyapunov_function(self):
        return self.V
    
    def get_lyapunov_derivative(self):
        return self.Vdot