# Matriz de productos: [Nombre, Categoría, Precio]
menu = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Pizza", "Comida rápida", 25000],
    ["Ensalada", "Saludable", 15000],
    ["Jugo natural", "Bebida", 8000],
    ["Sushi", "Gourmet", 40000],
    ["Pasta", "Gourmet", 30000]
]

# Parámetros de la promoción
categoria_objetivo = "Gourmet"
umbral_precio = 25000
descuento = 0.15

# Función para calcular precio final
def calcular_precio_final(producto):
    nombre, categoria, precio = producto
    
    if categoria == categoria_objetivo and precio > umbral_precio:
        precio_final = precio - (precio * descuento)
    else:
        precio_final = precio
    
    return precio_final

# Mostrar resultados
print("----- MENÚ CON PROMOCIÓN -----")

for producto in menu:
    nombre, categoria, precio = producto
    precio_final = calcular_precio_final(producto)
    
    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio}")
    print(f"Precio final: ${precio_final}")
    print("-----------------------------")