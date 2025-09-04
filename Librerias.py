import requests

# Obtener lista de países europeos desde la API
def obtener_paises_europa():
    url = "https://restcountries.com/v3.1/region/europe"
    respuesta = requests.get(url)
    return respuesta.json() if respuesta.status_code == 200 else []

# Búsqueda lineal
def busqueda_lineal(lista, objetivo):
    for i, item in enumerate(lista):
        if item.lower() == objetivo.lower():
            return i
    return -1

# Búsqueda binaria
def busqueda_binaria(lista, objetivo):
    izquierda, derecha = 0, len(lista) - 1
    objetivo = objetivo.lower()

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        valor = lista[medio].lower()
        if valor == objetivo:
            return medio
        elif valor < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

# Función principal de decisión
def desicion(eleccion, pais, lista_paises):
    nombres = sorted([p["name"]["common"] for p in lista_paises])
    indice = (
        busqueda_binaria(nombres, pais) if eleccion == 1 
        else busqueda_lineal(nombres, pais) if eleccion == 2 
        else -1
    )

    if indice == -1:
        return None

    # Obtener datos completos del país
    for p in lista_paises:
        if p["name"]["common"].lower() == pais.lower():
            return {
                "nombre": p["name"]["common"],
                "capital": p.get("capital", ["No tiene"])[0],
                "poblacion": p.get("population", "Desconocida"),
                "coordenadas": p.get("latlng", ["No disponibles"])
            }
    return None


