import sympy as sp
from linear_system import LinearSystem as ls
import numpy as np
import scipy.linalg as la
import plotly.graph_objects as go

class LyapunovVisualizer:
    def __init__(self, LS: ls):
        self.x1, self.x2 = sp.symbols('x1 x2')
        self.A_num = np.array(LS.get_matrix()).astype(float)
        self.x = sp.Matrix([self.x1, self.x2])
        self.V = None
        self.solve_lyapunov()

    def solve_lyapunov(self):
        # Solve A.T * P + P * A = -Q
        # For simple Lyapunov function, we can choose Q = I
        Q = np.eye(2)
        
        try:
             # scipy solves A P + P A^T = Q, so we pass A.T and -Q
            P = la.solve_continuous_lyapunov(self.A_num.T, -Q)
            
            # Construct V = x.T * P * x
            self.V = (self.x1 * P[0,0] * self.x1 + 
                      self.x1 * P[0,1] * self.x2 + 
                      self.x2 * P[1,0] * self.x1 + 
                      self.x2 * P[1,1] * self.x2)
            self.V = sp.simplify(self.V)
            
        except Exception as e:
            print(f"Could not solve Lyapunov equation: {e}")
            self.V = None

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