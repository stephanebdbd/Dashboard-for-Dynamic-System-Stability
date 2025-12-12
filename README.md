# Visualizing Stability: Educational Dashboard

Ce projet est un tableau de bord éducatif interactif conçu pour visualiser la stabilité des systèmes dynamiques. Il utilise **Python** et **Taipy** pour l'interface utilisateur, et **Plotly** pour les visualisations interactives.

## Scénarios Modélisés

Le tableau de bord permet d'explorer trois scénarios physiques différents :

1.  **Pharmacocinétique (Pharma)** : Modèle à deux compartiments montrant l'évolution de la concentration d'un médicament dans le sang et les tissus.
2.  **Flux Épidémique (Epidemic)** : Modélisation des flux de populations entre deux villes.
3.  **Circuit RC** : Comportement des tensions dans un circuit électrique avec résistances et condensateurs.

## Fonctionnalités

*   **Portrait de Phase** : Visualisation des trajectoires du système en fonction des conditions initiales, avec vecteurs de flux et isoclines.
*   **Fonction de Lyapunov** : Visualisation 3D de la fonction de Lyapunov associée pour analyser la stabilité.
*   **Paramètres Interactifs** : Ajustement en temps réel des constantes du système via des curseurs.
*   **Concepts Théoriques** : Panneau latéral expliquant les notions clés (valeurs propres, points d'équilibre, stabilité).

---

## Installation

Suivez ces étapes pour installer et exécuter le projet sur votre machine.

### Prérequis

*   **Python 3.8** ou supérieur installé.

### Étape 1 : Cloner ou télécharger le projet

Assurez-vous d'avoir les fichiers du projet dans un répertoire local.

### Étape 2 : Créer un environnement virtuel (Recommandé)

Il est conseillé d'utiliser un environnement virtuel pour isoler les dépendances du projet.

**Mac/Linux :**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows :**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### Étape 3 : Installer les dépendances

Installez toutes les bibliothèques nécessaires listées dans `requirements.txt` :

```bash
pip install -r requirements.txt
```

*Si le fichier `requirements.txt` est manquant, installez manuellement les paquets suivants :*
```bash
pip install taipy numpy scipy matplotlib plotly sympy
```

---

## Utilisation

Pour lancer le tableau de bord, exécutez le fichier principal `dashb.py` :

```bash
python3 dashb.py
```

Le serveur Taipy démarrera et l'application sera accessible dans votre navigateur (généralement à l'adresse `http://127.0.0.1:5000` ou un autre port indiqué dans le terminal).

## Structure du Projet

*   `dashb.py` : Point d'entrée de l'application (Interface et Logique principale).
*   `scenarios/` : Dossier contenant les classes de modélisation mathématique (`Analyse_Pharma.py`, `Epidemic_flux.py`, `RC_circuit.py`).
*   `visualisations/` : Dossier contenant les classes de génération des graphiques (`phase_portrait.py`, `lyapunov.py`).
*   `linear_system.py` : Moteur de résolution des systèmes linéaires différentiels.
*   `concepts_modsim.md` : Fichier Markdown contenant les définitions théoriques affichées dans l'application.
