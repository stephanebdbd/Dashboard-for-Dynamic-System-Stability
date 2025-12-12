# Stabilité des Systèmes Dynamiques: Notions

---

### **Condition Initiale** (d'une équation différentielle)
Il s'agit de la valeur de l'état du système au temps $t = 0$. C'est le point de départ de la trajectoire.

---

### **Valeur Propre**
Les valeurs propres représentent les racines de l'équation caractéristique associée à une matrice $A$. Elles sont les solutions $\lambda$ de l'équation :
$$ \det(A - \lambda I) = 0 $$
où :
*   $A$ : la matrice du système
*   $I$ : la matrice identité

---

### **Vecteur Propre**
Un vecteur non nul $v$ dont la direction reste invariante lorsqu'il subit une transformation linéaire par la matrice $A$. Il est seulement étiré ou compressé par le facteur $\lambda$ (la valeur propre associée). It satisfait :
$$ (A - \lambda_j I) v_j = 0 $$
où $v_j$ est le vecteur propre associé à la valeur propre $\lambda_j$.

---

### **Trajectoire** (d'un système)
Représente l'évolution des états du système dans le temps ($x(t)$), partant d'une condition initiale donnée.

---

### **Point d'Équilibre**
Un point $x^*$ où le système est stationnaire, c'est-à-dire où la dérivée de l'état est nulle ($\dot{x} = 0$). Si le système démarre à ce point, il y reste indéfiniment.

#### Stabilité d'un Point d'Équilibre
Le type de stabilité dépend du signe de la partie réelle des valeurs propres ($\lambda_1, \lambda_2$) :

*   **Nœud Stable** : $\lambda_1 < 0$ et $\lambda_2 < 0$ (Parties réelles négatives). Les trajectoires convergent vers le point.
*   **Nœud Instable** : $\lambda_1 > 0$ et $\lambda_2 > 0$ (Parties réelles positives). Les trajectoires s'éloignent du point.
*   **Point de Selle** (Instable) : Une valeur propre positive et l'autre négative ($\lambda_1 > 0, \lambda_2 < 0$). Les trajectoires s'approchent dans une direction mais s'éloignent dans l'autre.
*   **Foyer Stable** : Valeurs propres complexes conjuguées avec partie réelle négative. Les trajectoires spiralent vers le point.
*   **Foyer Instable** : Valeurs propres complexes conjuguées avec partie réelle positive. Les trajectoires spiralent en s'éloignant du point.

---

### **Définitions de Stabilité**

#### Système Stable
Un système est stable si, pour toute condition initiale proche du point d'équilibre, la trajectoire reste bornée (ne part pas à l'infini).

#### Système Asymptotiquement Stable
Un système est asymptotiquement stable si, en plus d'être stable, toutes les trajectoires tendent vers le point d'équilibre lorsque $t \to \infty$.

#### Système Instable
Un système est instable s'il existe au moins une condition initiale pour laquelle la trajectoire s'éloigne indéfiniment du point d'équilibre.

---

### **Portrait de Phase**
Une représentation graphique qui montre les trajectoires du système dans l'espace d'état (ex: $x_1$ vs $x_2$). Cela donne une vue d'ensemble du comportement qualitatif du système pour différentes conditions initiales.

---

### **Champ de Vecteurs** (Vecteurs Vitesse)
Ce sont les petites flèches affichées sur le portrait de phase.
*   En chaque point de l'espace, le vecteur vitesse indique la direction et la vitesse du changement d'état ($\dot{x} = Ax$).
*   L'ensemble de ces vecteurs permet de visualiser le "flot" du système.

---

### **Isoclines**
Courbes (ou droites pour les systèmes linéaires) où l'une des dérivées de l'état est nulle.
*   **Nullcline $x_1$** : Lieu où $\dot{x}_1 = 0$. Les vecteurs vitesse sont verticaux.
*   **Nullcline $x_2$** : Lieu où $\dot{x}_2 = 0$. Les vecteurs vitesse sont horizontaux.

Les isoclines divisent le plan de phase en régions où les signes des dérivées sont constants, ce qui aide à esquisser le portrait de phase à la main.
