import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# ==========================================
# 1. DÉFINITION DU SYSTÈME (EXEMPLE)
# ==========================================
# On prend un système linéaire simple (Foyer Stable)
# dx/dt = y
# dy/dt = -x - 0.5*y
def systeme_dynamique(state, t=0):
    x, y = state
    dx = y
    dy = -x - 0.5 * y
    return [dx, dy]

# Pour les méthodes de grille (Quiver/Streamplot), on a besoin d'une version
# qui prend des tableaux (matrices) en entrée, pas juste des scalaires.
def calcul_vecteurs_grille(X, Y):
    U = Y                   # dx/dt
    V = -X - 0.5 * Y        # dy/dt
    return U, V

# ==========================================
# 2. PRÉPARATION DE LA GRILLE
# ==========================================
# On définit les bornes du graphique (-5 à 5)
x_range = np.linspace(-5, 5, 20) # 20 points pour Quiver (sinon trop chargé)
y_range = np.linspace(-5, 5, 20)
X, Y = np.meshgrid(x_range, y_range)

# Calcul des vecteurs vitesse sur toute la grille
U, V = calcul_vecteurs_grille(X, Y)

# Pour Streamplot, on utilise souvent une grille plus fine pour que ce soit joli
x_fine = np.linspace(-5, 5, 100)
y_fine = np.linspace(-5, 5, 100)
X_fine, Y_fine = np.meshgrid(x_fine, y_fine)
U_fine, V_fine = calcul_vecteurs_grille(X_fine, Y_fine)


# ==========================================
# 3. AFFICHAGE DES 3 MÉTHODES
# ==========================================
fig, axs = plt.subplots(1, 3, figsize=(18, 5))

# --- MÉTHODE 1 : QUIVER (Champ de Vecteurs) ---
# C'est la méthode "brute" : elle affiche une flèche à chaque point de grille.
# Avantage : Montre bien la vitesse (taille des flèches).
# Inconvénient : Peut devenir illisible si les flèches sont trop longues/courtes.

# Normalisation optionnelle pour avoir des flèches de même taille (plus lisible)
Norme = np.sqrt(U**2 + V**2)
U_norm = U / Norme
V_norm = V / Norme

axs[0].quiver(X, Y, U_norm, V_norm, color='blue', alpha=0.6)
axs[0].set_title("Méthode 1 : Quiver (Champ de vecteurs)")
axs[0].set_xlabel("x1")
axs[0].set_ylabel("x2")
axs[0].grid(True)


# --- MÉTHODE 2 : STREAMPLOT (Lignes de Courant) ---
# C'est la méthode "esthétique" : elle trace des lignes continues automatiquement.
# Avantage : Très propre, idéal pour visualiser le "flot" global.
# Inconvénient : On ne choisit pas exactement où passent les lignes.

axs[1].streamplot(X_fine, Y_fine, U_fine, V_fine, density=1.2, color='green')
axs[1].set_title("Méthode 2 : Streamplot (Lignes de courant)")
axs[1].set_xlabel("x1")
axs[1].grid(True)


# --- MÉTHODE 3 : ODEINT (Trajectoires Réelles) ---
# C'est la méthode "simulation" : on choisit des points de départ précis (x0).
# Avantage : Montre l'évolution exacte dans le temps (utile pour la perturbation).
# Inconvénient : Il faut choisir manuellement les points de départ.

# On choisit quelques conditions initiales au hasard
conditions_initiales = [[4, 4], [-4, 4], [-4, -4], [4, -4], [0.1, 0.1]]
t = np.linspace(0, 15, 500) # Temps de simulation

# On trace aussi le champ quiver léger en fond pour le contexte
axs[2].quiver(X, Y, U_norm, V_norm, color='gray', alpha=0.2)

for x0 in conditions_initiales:
    # Résolution numérique
    sol = odeint(systeme_dynamique, x0, t)
    # Affichage de la courbe
    axs[2].plot(sol[:, 0], sol[:, 1], linewidth=2, label=f'Start {x0}')
    # Affichage du point de départ (rond) et de fin (croix)
    axs[2].plot(x0[0], x0[1], 'o', color='black') # Départ

axs[2].set_title("Méthode 3 : Odeint (Trajectoires simulées)")
axs[2].set_xlabel("x1")
axs[2].grid(True)
axs[2].set_xlim(-5, 5)
axs[2].set_ylim(-5, 5)

plt.tight_layout()
plt.show()