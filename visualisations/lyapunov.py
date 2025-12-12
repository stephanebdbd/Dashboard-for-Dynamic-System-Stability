import numpy as np
import sympy as sp
from scipy.linalg import solve_continuous_lyapunov
from linear_system import LinearSystem as ls
import plotly.graph_objects as go

class LyapunovVisualizer:
    def __init__(self, LS: ls):
        self.x1, self.x2 = sp.symbols('x1 x2')
        self.x = sp.Matrix([self.x1, self.x2])
        self.A = None
        self.xdot = None
        self.V, self.Vdot = None, None
        self.a, self.b, self.c = sp.symbols('a b c', real=True)
        self.set_lyapunov_matrix(LS)

    def set_lyapunov_matrix(self, LS: ls):
        self.A = LS.get_matrix()
        self.xdot = sp.Matrix(self.A * self.x)
        self.set_lyapunov_function()

    def set_lyapunov_function(self):
        try:
            A_num = np.array(self.A)
            P = solve_continuous_lyapunov(A_num.T, -np.eye(2))
            self.a, self.b, self.c = P[0,0], P[0,1], P[1,1]
            
            self.V = self.a*self.x1**2 + 2*self.b*self.x1*self.x2 + self.c*self.x2**2
            grad_V = sp.Matrix([sp.diff(self.V, self.x1), sp.diff(self.V, self.x2)])
            self.Vdot = (grad_V.T * self.xdot)[0, 0]
            
            self.V = sp.simplify(self.V)
            self.Vdot = sp.simplify(self.Vdot)
        except Exception as e:
            print("Erreur lors du calcul de la fonction de Lyapunov :", e)
            self.V, self.Vdot = None, None

    def get_lyapunov_function(self):
        return self.V
    
    def get_lyapunov_derivative(self):
        return self.Vdot

    def get_plotly_figure(self, x_lim=10, y_lim=10):
        # Create callable function from symbolic expression
        if self.V is None:
            return go.Figure()

        V_func = sp.lambdify((self.x1, self.x2), self.V, 'numpy')

        # Generate meshgrid
        x = np.linspace(-x_lim, x_lim, 100)
        y = np.linspace(-y_lim, y_lim, 100)
        X, Y = np.meshgrid(x, y)
        
        # Calculate Z values
        Z = V_func(X, Y)

        # Create Plotly Figure
        fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis', opacity=0.8)])

        fig.update_layout(
            title='Lyapunov Function V(x)',
            width=None,
            height=700,
            scene=dict(
                xaxis_title='x1',
                yaxis_title='x2',
                zaxis_title='V(x)',
                xaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', backgroundcolor='#16213e'),
                yaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', backgroundcolor='#16213e'),
                zaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', backgroundcolor='#16213e')
            ),
            margin=dict(l=0, r=0, b=0, t=50),
            paper_bgcolor='#16213e',
            font=dict(color='#e9ecef', family="Outfit")
        )

        return fig