



"""

TELECHARGEZ  SHINY 

executer:    shiny run --reload main.py
-> cliquez sur le lien HTTPs affiché dans votre terminal


"""




from shiny import App, ui

app_ui = ui.page_fluid(
    
    # Mathjax pour afficher formules correctement
    ui.HTML("""
    <script type="text/javascript" async
      src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.js">
    </script>
    """),

    # titre
    ui.div(
        ui.h2("INFO-F-305: Stabilité des Systèmes Dynamiques"),
        style="text-align: center; margin-top: 20px;"
    ),

    ui.br(), # espace

    # Menu
    ui.navset_tab(

        # Page principale
        ui.nav_panel(
            "Accueil",
            ui.p("Sélectionnez une page :"),
            ui.tags.ul(
                ui.tags.li("Page 1 : Recueil de concepts"),
                ui.tags.li("Page 2"),
                ui.tags.li("Page 3")
            )
        ),

        # Page 1 : Recueil de concepts
        ui.nav_panel(
            "Page 1",
            ui.h3("Recueil de concepts"),

            ui.br(),

            
            ui.h5("Condition initiale (d'une équation différentielle)", style="color: red; margin-bottom: 5px;"),
            ui.p("Il s'agit de la valeur du système au temps t = 0."),
            ui.br(),

            
            ui.h5("Valeur propre", style="color: red; margin-bottom: 5px;"),
            ui.p("Les valeurs propres représentent les racines de l'équation caractéristique associée à une matrice. Elles sont les solutions à l'équation ci-dessous:"),
            ui.HTML(r"$$\det(A - \lambda I) = 0$$"),
            ui.p("A: la matrice et I: matrice identité."),
            ui.br(),

          
            ui.h5("Vecteur propre", style="color: red; margin-bottom: 5px;"),
            ui.p("Un vecteur dont la direction reste la même lorsqu'il subit une transformation par une matrice. Il peut seulement être étiré ou compressé."),
            ui.HTML(r"$$ (A - \lambda_j I) \vec{v}_j = 0 $$"),
            ui.p("Avec A: notre matrice, Vj: le vecteur propre associé à la valeur propre j."),
            ui.br(),

            
            ui.h5("Trajectoire (d'un système)", style="color: red; margin-bottom: 5px;"),
            ui.p("Représente l'évolution des états du système dans le temps, à partir d'une condition initiale donnée."),
            ui.br(),

           
            ui.h5("Point d'équilibre", style="color: red; margin-bottom: 5px;"),
            ui.p("Point à partir duquel la trajectoire coïncide avec la condition initiale."),
            ui.br(),

           
            ui.h5("Système stable", style="color: red; margin-bottom: 5px;"),
            ui.p("Un système dynamique linéaire est dit stable si son mouvement libre est limité pour chaque valeur de la condition initiale."),
            ui.br(),

          
            ui.h5("Système asymptotiquement stable", style="color: red; margin-bottom: 5px;"),
            ui.p("Un système dynamique linéaire est asymptotiquement stable si son mouvement libre tend vers le point d'équilibre lorsque t → ∞, pour chaque valeur de la condition initiale."),
            ui.br(),

           
            ui.h5("Système instable", style="color: red; margin-bottom: 5px;"),
            ui.p("Un système dynamique linéaire est dit instable s'il existe au moins une condition initiale telle que le mouvement libre qui en suit est non limité."),
            ui.br()
        ),

        # Page 2
        ui.nav_panel(
            "Page 2",
            ui.h3("Page 2"),
            ui.p("Contenu de la page 2")
        ),

        # Page 3
        ui.nav_panel(
            "Page 3",
            ui.h3("Page 3"),
            ui.p("Contenu de la page 3")
        )
    )
)

def server(input, output, session):
    pass

app = App(app_ui, server)
