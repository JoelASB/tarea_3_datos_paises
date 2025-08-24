# Instalar widgets si no están
!pip install ipywidgets requests

import requests
import ipywidgets as widgets
from IPython.display import display, HTML

# Obtener datos de la API
url = "https://restcountries.com/v3.1/all"
response = requests.get(url)
countries_data = response.json()

# Crear diccionario {Nombre país: detalles}
countries = {}
if isinstance(countries_data, list):
    for c in countries_data:
        if isinstance(c, dict):
            name = c.get("name", {}).get("common", "Desconocido")
            population = c.get("population", "No disponible")
            currencies = list(c.get("currencies", {}).keys())
            currency = currencies[0] if currencies else "No disponible"
            flag = c.get("flags", {}).get("png", "")

            countries[name] = {
                "poblacion": population,
                "moneda": currency,
                "bandera": flag
            }

# --- Función al seleccionar país ---
def mostrar_detalles(change):
    pais = dropdown.value
    detalles = countries[pais]
    output.clear_output()
    with output:
        display(HTML(f"""
            <h3>{pais}</h3>
            <p><b>Población:</b> {detalles['poblacion']}</p>
            <p><b>Moneda:</b> {detalles['moneda']}</p>
            <img src="{detalles['bandera']}" width="150">
        """))

# --- Crear lista desplegable ---
dropdown = widgets.Dropdown(
    options=sorted(countries.keys()) if countries else [],
    description='País:',
    style={'description_width': 'initial'},
    layout=widgets.Layout(width='400px')
)
dropdown.observe(mostrar_detalles, names='value')

# --- Cuadro de búsqueda ---
search_box = widgets.Text(
    placeholder='Escribe un país (ejemplo: Peru)',
    description='Buscar:',
    layout=widgets.Layout(width='400px')
)

search_button = widgets.Button(
    description="🔍 Buscar",
    button_style='success',
    layout=widgets.Layout(width='120px')
)

output = widgets.Output()

def buscar_pais(b):
    nombre = search_box.value.strip()
    if not nombre:
        with output:
            output.clear_output()
            print("⚠️ Ingresa un nombre de país.")
        return

    url = f"https://restcountries.com/v3.1/name/{nombre}"
    response = requests.get(url)

    output.clear_output()
    if response.status_code == 200:
        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            data = data[0]
            nombre = data.get("name", {}).get("common", "Desconocido")
            poblacion = data.get("population", "No disponible")
            currencies = list(data.get("currencies", {}).keys())
            moneda = currencies[0] if currencies else "No disponible"
            bandera = data.get("flags", {}).get("png", "")

            with output:
                display(HTML(f"""
                    <h3>{nombre}</h3>
                    <p><b>Población:</b> {poblacion}</p>
                    <p><b>Moneda:</b> {moneda}</p>
                    <img src="{bandera}" width="150">
                """))
        else:
            with output:
                print("❌ No se encontró el país.")
    else:
        with output:
            print("❌ No se encontró el país.")

search_button.on_click(buscar_pais)

# --- Mostrar todo ---
display(dropdown, search_box, search_button, output)
