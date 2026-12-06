def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15 % de descuento
    si pertenece a la categoría objetivo y supera el umbral de precio base.
    
    Parámetros:
        producto (list): Lista con formato [Nombre, Categoría, Precio base]
        categoria_objetivo (str): Categoría elegible para la promoción
        umbral_precio (float): Precio mínimo (estricto) para aplicar el descuento
        
    Retorna:
        float: Precio final del producto
    """
    nombre, categoria, precio_base = producto
    
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    
    return float(precio_base)


def procesar_promociones_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú y muestra el nombre, precio base y precio final
    de cada producto.
    """
    print(f"Promoción activa: 15% de descuento en '{categoria_objetivo}' mayores a ${umbral_precio:,.2f}\n")
    print(f"{'Producto':<28} | {'Precio Base':>14} | {'Precio Final':>14}")
    print("-" * 62)
    
    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio)
        
        print(f"{nombre:<28} | ${precio_base:>13,.2f} | ${precio_final:>13,.2f}")


# 1. Definición de la matriz del menú: [Nombre del producto, Categoría, Precio base]
menu_restaurante = [
    ["Bandeja Paisa", "Platos Fuertes", 38000],
    ["Salmón a la Plancha", "Platos Fuertes", 45000],
    ["Pechuga Gratinada", "Platos Fuertes", 28000],
    ["Limonada de Coco", "Bebidas", 11000],
    ["Jugo Natural en Agua", "Bebidas", 7500],
    ["Cheesecake de Frutos Rojos", "Postres", 15000],
    ["Empanadas Vallunas (x3)", "Entradas", 12000]
]

# 2. Parámetros de la promoción
CATEGORIA_PROMO = "Platos Fuertes"
UMBRAL_PRECIO = 30000

# 3. Ejecución del programa
if __name__ == "__main__":
    procesar_promociones_menu(menu_restaurante, CATEGORIA_PROMO, UMBRAL_PRECIO)