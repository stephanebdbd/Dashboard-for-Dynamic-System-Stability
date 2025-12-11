### ***INFO-F-305: Stabilité des Systèmes Dynamiques Notions***







###### **Condition initiale** (d'une équation différentielle)

Il s'agit de la valeur du système au temps t = 0.









###### **Valeur propre**

Les valeurs propres représentent les racines de l'équation caractéristique associée à une matrice. Elles sont les solutions à l'équation ci-dessous:



det( A - lambda \* I) = 0



A: la matrice et I: matrice identité.











###### **Vecteur propre**

Un vecteur dont la direction reste la même lorsqu'il subit une transformation par une matrice. Il peut seulement être étiré ou compressé.



det( A - lambda\_j \* I ) \* v\_j  = 0



Avec A: notre matrice, Vj: le vecteur propre associé à la valeur propre j.













###### **Trajectoire (d'un système)**

Représente l'évolution des états du système dans le temps, à partir d'une condition initiale donnée.











###### **Point d'équilibre**

Point à partir duquel la trajectoire coïncide avec la condition initiale.



**-> stabilité d'un point d'équilibre:**



&nbsp;      	->  point d'équilibre = **"Nœud Stable"**

		si lambda\_1 < 0   et lambda\_2 < 0 



&nbsp;	->  point d'équilibre = **"Nœud Instable"**

		si lambda\_1 > 0   et lambda\_2 > 0



&nbsp;	-> point d'équilibre est instable = **"Point de Selle"**

	        si lambda\_i > 0   et lambda\_j < 0  



&nbsp;	-> point d'équilibre = "**Foyer stable"**

&nbsp;	   Type de point d'équilibre, où les trajectoires du système tournent autour tout en se rapprochant.



&nbsp;	-> point d'équilibre = "**Foyer instable"**

&nbsp;	   Type de point d'équilibre, où les trajectoires du système tournent autour tout en s'éloignant.





(lambda sont les valeurs propres)









###### **Système stable**

Un système dynamique linéaire est dit stable si son mouvement libre est limité pour chaque valeur de la condition initiale.









###### **Système asymptotiquement stable**

Un système dynamique linéaire est asymptotiquement stable si son mouvement libre tend vers le point d'équilibre lorsque t → ∞, pour chaque valeur de la condition initiale.









###### **Système instable**

Un système dynamique linéaire est dit instable s'il existe au moins une condition initiale telle que le mouvement libre qui en suit est non limité.









###### **Portrait de phase** 

Représentation graphique qui fournit une vue d'ensemble du comportement qualitatif d'un système dynamique, en visualisant l'évolution de ses trajectoires.









###### **Vecteur vitesse** 

(-> les tous petits vecteurs (fleches) apparaissant en grande quantité sur portrait de phase)



Le Vecteur vitesse représente le vecteur obtenu en resolvant le système en un point de l'espace. 

Ils peuvent donc être représentés en tout point de l'espace.

Et pour une grande quantité de points, ces vecteurs vitesses nous permettent d'obtenir une estimation du comportement d'un système.







###### **Isoclines**

Droites ou courbes pour lesquelles les l'une des dérivées du système est nulle.



&nbsp;     -> elles divisent portrait de phase en région où les signes de x'1 et x'2 changent, déterminant ainsi le direction des vecteurs vitesse.

&nbsp;     -> Sur les Isoclines: -> vecteur vitesse sont alignés horizontalement (quand x'2 = 0)

&nbsp;                           -> verticalement (quand x'1 = 0)



























