import numpy as np
import matplotlib.pyplot as plt
import linear_system as ls
import scipy.integrate as spi

class PhasePortrait:
    def __init__(self, LS:ls, xlim:float, ylim:float, title="Phase Portrait"):
        self.ls = LS
        self.A = self.ls.get_matrix()
        self.initial_conditions = self.ls.get_initial_conditions()
        self.xlim = xlim
        self.ylim = ylim
        self.perturbations = []
        self.fig = plt.figure(xlim=self.xlim, ylim=self.ylim)
        self.flow_vectors = None
        self.eigen_vectors = None
        self.isoclines = None
        self.velocity_vectors = None
        self.compute_phase_portrait(title)

    def compute_phase_portrait(self, title):
        self.compute_flow_vectors()
        self.compute_eigen_vectors()
        self.compute_isoclines()
        self.compute_velocity_vectors()
        self.fig.suptitle(title)
    
    def compute_flow_vectors(self):
        x1, x2 = np.meshgrid(np.arrange(-self.xlim, self.xlim+0.1, 0.2), np.arrange(-self.ylim, self.ylim+0.1, 0.2))
        x1_values = self.A[0,0]*x1 + self.A[0,1]*x2
        x2_values = self.A[1,0]*x1 + self.A[1,1]*x2
        
        norms = np.sqrt(x1_values**2 + x2_values**2)
        x1_normalized = x1_values / norms
        x2_normalized = x2_values / norms

        vector_scale = 25
        self.flow_vectors = (x1, x2, x1_normalized * vector_scale, x2_normalized * vector_scale)

    def compute_eigen_vectors(self):
        v = np.linalg.eig(self.A)[1]
        line_range = np.linspace(-self.xlim, self.xlim, 100)
        v = np.real(v)

        if v[0, 0] != 0:
            eigenvector_1 = (v[1, 0] / v[0, 0]) * line_range
            plt.plot(line_range, eigenvector_1, color="green", label='v_1')
        if v[0, 1] != 0:
            eigenvector_2 = (v[1, 1] / v[0, 1]) * line_range
            plt.plot(line_range, eigenvector_2, color="green", label='v_2')
        if v[0, 0] != 0 and v[0, 1] != 0:
            plt.quiver([0, 0], [0, 0], v[0, :], v[1, :], angles='xy', scale_units='xy', 
                      scale=1, linewidth=2, color='darkgreen')
        
        plt.legend()
        self.eigen_vectors = v

    def compute_isoclines(self):
        line_range = np.linspace(-self.xlim, self.xlim, 100)
        if self.A[0,1] != 0:
            isocline_1 = - (self.A[0,0]/self.A[0,1]) * line_range
            plt.plot(line_range, isocline_1, color='blue', label='Isocline 1')
        if self.A[1,1] != 0:
            isocline_2 = - (self.A[1,0]/self.A[1,1]) * line_range
            plt.plot(line_range, isocline_2, color='red', label='Isocline 2')
        plt.legend()
        self.isoclines = (isocline_1 if self.A[0,1] != 0 else None, 
                         isocline_2 if self.A[1,1] != 0 else None)

    def compute_velocity_vectors(self):
        x1, x2 = np.meshgrid(np.arrange(-self.xlim, self.xlim+0.1, 0.2), np.arrange(-self.ylim, self.ylim+0.1, 0.2))
        
        x1_values = self.A[0,0]*x1 + self.A[0,1]*x2
        x2_values = self.A[1,0]*x1 + self.A[1,1]*x2

        norms = np.sqrt(x1_values**2 + x2_values**2)
        x1_normalized = x1_values / norms
        x2_normalized = x2_values / norms

        vector_scale = 25
        self.velocity_vectors = (x1, x2, x1_normalized * vector_scale, x2_normalized * vector_scale)

    def trajectoires(self):
        def xdot(t, X):
            return self.A @ X
        sol = spi.solve_ivp(xdot, [self.xlim, self.ylim], self.initial_conditions, t_eval=np.linspace(self.xlim, self.ylim, 250))
        plt.plot(sol.y[0, :], sol.y[1, :], color='orange', label="Trajectoire ("+r"$\dot{x}(0)$"+f" = {self.initial_conditions})")

    def set_initial_conditions(self, initial_conditions):
        self.initial_conditions = initial_conditions
        self.ls.set_initial_conditions(initial_conditions)
        self.compute_phase_portrait(self.fig._suptitle.get_text())

    def add_perturbation(self, perturbation):
        self.perturbations.append(perturbation)
        self.set_initial_conditions(perturbation)
    
    def remove_perturbation(self, perturbation):
        self.perturbations.remove(perturbation)
        self.set_initial_conditions(self.initial_conditions)

    def get_phase_portrait_dict(self):
        return {
            "eigen_vectors": self.eigen_vectors,
            "flow_vectors": self.flow_vectors,
            "isoclines": self.isoclines,
            "velocity_vectors": self.velocity_vectors,
            "perturbations": self.perturbations
        }
