# Nombre del Estudiante: Daniel Esteban Jaramillo Ruiz
# Grupo: 213022_183
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría Propia
# Problema Seleccionado: Problema 3 - Auditoría de Inventario

def calcular_pedido(stock_actual, stock_minimo):
    """
    Módulo para calcular la cantidad exacta que se debe pedir de un artículo.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def auditar_inventario():
    # Matriz inicial con los 5 artículos requeridos [Código, Nombre, Stock Actual, Mínimo]
    inventario = [
        ["ART01", "Mouse Óptico", 12, 15],
        ["ART02", "Teclado Mecánico", 8, 5],
        ["ART03", "Monitor 24 pulgadas", 3, 6],
        ["ART04", "Cable HDMI", 25, 20],
        ["ART05", "Diademas Gamer", 2, 10]
    ]
    
    print("--- REPORTE DE AUDITORÍA DE INVENTARIO ---")
    print("Generando lista de pedidos...\n")
    
    # Recorremos la matriz fila por fila para evaluar cada producto
    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamamos al módulo que calcula el pedido
        cantidad_a_pedir = calcular_pedido(stock_actual, stock_minimo)
        
        # Mostramos la salida según lo que nos devolvió la función
        if cantidad_a_pedir > 0:
            print(f"- {nombre}: Se deben solicitar {cantidad_a_pedir} unidades.")
        else:
            print(f"- {nombre}: Stock suficiente. (0 unidades a pedir)")

# Ejecutamos el programa principal
if __name__ == "__main__":
    auditar_inventario()