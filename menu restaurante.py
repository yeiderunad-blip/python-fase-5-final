# MATRIZ DEL MENÚ

menu = [
    ["Hamburguesa", "Comida rápida", 25000],
    ["Pizza", "Comida rápida", 30000],
    ["Jugo Natural", "Bebidas", 12000],
    ["Gaseosa", "Bebidas", 8000],
    ["Café", "Bebidas", 15000],
    ["Helado", "Postres", 10000]
]

# FUNCIÓN PARA CALCULAR PRECIO FINAL

def calcular_precio_final(categoria, precio):

    if categoria == "Bebidas" and precio > 10000:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final

# RECORRER MATRIZ

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    precio_final = calcular_precio_final(categoria, precio)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base:", precio)
    print("Precio final:", precio_final)
    print("----------------------------")
