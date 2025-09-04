import Librerias as lib

# Obtener países
paises = lib.obtener_paises_europa()
if not paises:
    print("No se pudo cargar la lista de países.")
    exit()

# Mostrar lista de países
print("Países disponibles en Europa:")
for p in sorted([pais["name"]["common"] for pais in paises]):
    print("-", p)

# Entrada de datos
pais_usuario = input("\nElige un país: ").strip()
print("\nMétodo de búsqueda: \n1 - Binaria\n2 - Lineal")
eleccion = int(input("Opción: "))

# Buscar país
resultado = lib.desicion(eleccion, pais_usuario, paises)

# Mostrar resultado
if resultado:
    print("\nResultado:")
    print(f"País: {resultado['nombre']}")
    print(f"Capital: {resultado['capital']}")
    print(f"Población: {resultado['poblacion']}")
    print(f"Coordenadas: {resultado['coordenadas']}")
else:
    print(f"\nEl país '{pais_usuario}' no se encontró.")
