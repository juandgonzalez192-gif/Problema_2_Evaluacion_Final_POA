'''
•   Nombre del estudiante: Juan Daniel González Carrasco
•   Grupo: 213022_277
•   Programa: Ingenieria de sistemas
'''
# Configuracion del idioma de mi region para mostrar los numeros con el formato adecuado
import locale
locale.setlocale(locale.LC_ALL, 'es_CO.UTF-8')


# Función para aplicar un descuento del 15% a los productos de una categoría específica si su precio base supera un umbral dado
def aplicarDescuento(matriz, categoria, umbral, descuento):	
	resultado = matriz.copy()
	for producto in matriz:
		if producto[1] == categoria and producto[2] > umbral:
			# Aplicar el descuento al producto añadiendo una nueva columna con el precio con descuento
			producto.append(producto[2] * (1 - descuento))
		# Si el producto no cumple con las condiciones, se mantiene sin cambios en la matriz de resultados
		else:
			producto.append(producto[2])
	return resultado

# Funcion que muestra en una tabla bien formateada una matriz de productos con sus respectivos encabezados
def mostrarMatriz(matriz, encabezado):
	# Imprimir el encabezado de la tabla
	print(f"{encabezado[0]:<20} {encabezado[1]:<15} {encabezado[2]:<15} {encabezado[3] if len(encabezado) > 3 else '':<20}")
	print("-" * 70)
	# Imprimir cada fila de la matriz con el formato adecuado
	for producto in matriz:
		if len(encabezado) > 3:
			print(f"{producto[0]:<20} {producto[1]:<15} {locale.currency(producto[2], grouping=True):<15} {locale.currency(producto[3], grouping=True):<20}")
		else:
			print(f"{producto[0]:<20} {producto[1]:<15} {locale.currency(producto[2], grouping=True):<15}")

# Matriz de productos de un restaurante:
# Columna 0: Nombre del producto
# Columna 1: Categoría del producto
# Columna 2: Precio base del producto
productosRestaurante = [
	["Hamburguesa", "Comida", 9000],
	["Ensalada César", "Comida", 7000],
	["Coca-Cola", "Bebida", 2500],
	["Agua Mineral", "Bebida", 1500],
	["Pastel de Chocolate", "Postre", 5000],
	["Helado de Vainilla", "Postre", 4000]
]

categoriaObjetivo = "Comida"
umbralPrecio = 6500
descuento = 0.15

# Aplicar el descuento a los productos de la categoría objetivo y mostrar los resultados
productosConDescuento = aplicarDescuento(productosRestaurante, categoriaObjetivo, umbralPrecio, descuento)

# Lista con encabezados de la matriz de productos
encabezado1 = ["Producto", "Categoría", "Precio Base"]
encabezado2 = ["Producto", "Categoría", "Precio Base", "Precio con Descuento"]

# Mostrar la matriz original de productos
print("\nMatriz de productos:")
mostrarMatriz(productosRestaurante, encabezado1)

# Mostrar la matriz de productos con descuento aplicado
print("\nMatriz de productos con descuento aplicado:")
mostrarMatriz(productosConDescuento, encabezado2)