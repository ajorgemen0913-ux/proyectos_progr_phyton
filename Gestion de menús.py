# Nombre: Alexander Jorge Meneses
# Grupo: 213022_412
# Programa: Ingeniería de Telecomunicaciones
# Fase 5 - POA
# Código Fuente: autoría propia


# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        return precio_base * 0.85  # Descuento del 15%
    else:
        return precio_base
# Matriz de productos
productos = [
    ["Jugo Natural", "Bebidas", 12000],
    ["Gaseosa", "Bebidas", 8000],
    ["Hamburguesa", "Comidas", 15000],
    ["Pizza", "Comidas", 20000],
    ["Café", "Bebidas", 11000],
    ["Helado", "Postres", 9000]
]
# Entradas del usuario
categoria_objetivo = input("Ingrese la categoría objetivo: ")
umbral_precio = float(input("Ingrese el umbral de precio: "))
print("\nPROMOCIÓN DEL 15%")
print("-" * 40)
# Procesamiento de los productos
for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral_precio
    )
    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("-" * 40)
