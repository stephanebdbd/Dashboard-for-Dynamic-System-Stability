import numpy as np
import linear_system as ls
import scipy.integrate as spi
import plotly.graph_objects as go
import plotly.figure_factory as ff

class PhasePortrait:
    def __init__(self, LS:ls, xlim:float, ylim:float, title="Phase Portrait", xmin:float=None, ymin:float=None, normalize_vectors=True):
        self.ls = LS
        self.A = self.ls.get_matrix()
        self.initial_conditions = self.ls.get_initial_conditions()
        self.xlim = xlim
        self.ylim = ylim
        self.xmin = xmin if xmin is not None else -xlim
        self.ymin = ymin if ymin is not None else -ylim
        self.normalize_vectors = normalize_vectors
        self.title = title
        self.perturbations = []
        
        self.flow_vectors = None
        self.eigen_vectors = None
        self.isoclines = None
        self.trajectory_data = None
        
        self.compute_phase_portrait()

    def compute_phase_portrait(self):
        self.compute_flow_vectors()
        self.compute_eigen_vectors()
        self.compute_isoclines()
        self.trajectoires()


    def compute_flow_vectors(self):
        x_range = np.arange(self.xmin, self.xlim+0.1, 0.5)
        y_range = np.arange(self.ymin, self.ylim+0.1, 0.5)
        
        x1, x2 = np.meshgrid(x_range, y_range)
        
        x1_values = self.A[0,0]*x1 + self.A[0,1]*x2
        x2_values = self.A[1,0]*x1 + self.A[1,1]*x2
        
        if self.normalize_vectors:
            norms = np.sqrt(x1_values**2 + x2_values**2)
            norms[norms==0] = 1 
            
            x1_final = x1_values / norms
            x2_final = x2_values / norms
            vector_scale = 1.0
        else:
            x1_final = x1_values
            x2_final = x2_values
            vector_scale = 0.5

        self.flow_vectors = (x_range, y_range, x1_final * vector_scale, x2_final * vector_scale)

    def compute_eigen_vectors(self):
        v = np.linalg.eig(self.A)[1]
        v = np.real(v)
        self.eigen_vectors = v

    def compute_isoclines(self):
        line_range = np.linspace(-self.xlim, self.xlim, 100)
        isocline_1 = None
        isocline_2 = None
        
        if self.A[0,1] != 0:
            isocline_1 = - (self.A[0,0]/self.A[0,1]) * line_range
        if self.A[1,1] != 0:
            isocline_2 = - (self.A[1,0]/self.A[1,1]) * line_range
            
        self.isoclines = (isocline_1, isocline_2)

    def trajectoires(self):
        def xdot(t, X):
            return self.A @ X
        
        sol = spi.solve_ivp(xdot, [0, 20], self.initial_conditions, t_eval=np.linspace(0, 20, 500))
        self.trajectory_data = sol.y

    def set_initial_conditions(self, initial_conditions):
        self.initial_conditions = initial_conditions
        self.ls.set_initial_conditions(initial_conditions)
        self.compute_phase_portrait()

    def add_perturbation(self, perturbation):
        self.perturbations.append(perturbation)
        self.set_initial_conditions(perturbation)
    
    def remove_perturbation(self, perturbation):
        if perturbation in self.perturbations:
            self.perturbations.remove(perturbation)
        self.set_initial_conditions([1.0, 1.0]) # Reset to default or handle usage

    def get_plotly_figure(self):
        fig = go.Figure()

        bg_color = '#16213e'
        text_color = '#e9ecef'
        grid_color = 'rgba(255, 255, 255, 0.1)'
        primary_color = '#ff6b6b'
        secondary_color = '#4ecdc4'

        if self.flow_vectors:
            x, y, u, v = self.flow_vectors
            
            streamlines = ff.create_streamline(
                x=x, 
                y=y, 
                u=u, 
                v=v,
                arrow_scale=0.15,
                density=1.5, 
                name='Champ de vecteurs'
            )

            for trace in streamlines.data:
                trace.line.color = 'rgba(255, 255, 255, 0.15)' 
                fig.add_trace(trace)

        if self.eigen_vectors is not None:
             v = self.eigen_vectors
             line_range = np.linspace(-self.xlim, self.xlim, 100)
             if v[0, 0] != 0:
                y_vals = (v[1, 0] / v[0, 0]) * line_range
                fig.add_trace(go.Scatter(x=line_range, y=y_vals, mode='lines', name='Eigenvector v1', line=dict(color=secondary_color, dash='dash', width=1)))
             if v[0, 1] != 0:
                y_vals = (v[1, 1] / v[0, 1]) * line_range
                fig.add_trace(go.Scatter(x=line_range, y=y_vals, mode='lines', name='Eigenvector v2', line=dict(color=secondary_color, dash='dash', width=1)))

        if self.isoclines:
             iso1, iso2 = self.isoclines
             line_range = np.linspace(-self.xlim, self.xlim, 100)
             if iso1 is not None:
                 fig.add_trace(go.Scatter(x=line_range, y=iso1, mode='lines', name='Nullcline x1 (dx/dt=0)', line=dict(color='rgba(100, 149, 237, 0.5)', width=2))) # Cornflower blue
             if iso2 is not None:
                 fig.add_trace(go.Scatter(x=line_range, y=iso2, mode='lines', name='Nullcline x2 (dy/dt=0)', line=dict(color='rgba(255, 127, 80, 0.5)', width=2))) # Coral

        if self.trajectory_data is not None:
            # Main Trajectory - Bright & Thick
            fig.add_trace(go.Scatter(x=self.trajectory_data[0], y=self.trajectory_data[1], mode='lines', name='Current State', line=dict(color='#ffd700', width=4, shape='spline')))
            fig.add_trace(go.Scatter(x=[self.trajectory_data[0][0]], y=[self.trajectory_data[1][0]], mode='markers', name='Start', marker=dict(size=14, color='#ffd700', symbol='circle-open', line=dict(width=2))))
            
        # Equilibrium Point (0,0)
        fig.add_trace(go.Scatter(x=[0], y=[0], mode='markers', name='Equilibrium', marker=dict(size=15, color='white', symbol='cross')))

        fig.update_layout(
            title=dict(text=self.title, font=dict(size=24, color=text_color)),
            xaxis_title="x1",
            yaxis_title="x2",
            xaxis=dict(range=[self.xmin, self.xlim], constrain="domain", gridcolor=grid_color, zerolinecolor=grid_color),
            yaxis=dict(range=[self.ymin, self.ylim], scaleanchor="x", scaleratio=1, gridcolor=grid_color, zerolinecolor=grid_color),
            width=None,
            height=700,
            showlegend=True,
            legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color=text_color)),
            plot_bgcolor=bg_color,
            paper_bgcolor=bg_color,
            font=dict(color=text_color, family="Outfit")
        )

        return fig

    def get_perturbations(self):
        return self.perturbations