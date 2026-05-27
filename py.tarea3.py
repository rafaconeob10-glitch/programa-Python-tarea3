# ==========================================
# 1. MATRIZ DE INVENTARIO (Datos de prueba)
# ==========================================
# Estructura: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["ART001", "Pilas AA", 15, 50],
    ["ART002", "Cinta Adhesiva", 40, 30],
    ["ART003", "Cuadernos A4", 8, 20],
    ["ART004", "Bolígrafos Azules", 100, 80],
    ["ART005", "Calculadoras", 3, 15]
]

# ==========================================
# 2. MÓDULO (Función para calcular pedido)
# ==========================================
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Aplica la lógica de negocio para determinar 
    la cantidad exacta a reabastecer.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# ==========================================
# 3. PROCESAMIENTO Y SALIDA DE DATOS
# ==========================================
print("=============================================")
# Encabezados con formato tabular simple
print(f"{'ARTÍCULO':<25} | {'CANTIDAD A PEDIR'}")
print("=============================================")

# Recorremos la matriz fila por fila
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    # Llamada al módulo/función
    cantidad_pedido = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    
    # Solo mostramos en el reporte si realmente se necesita pedir (opcional, pero más limpio)
    # Si prefieres mostrar todos (incluso los que van en 0), puedes quitar este 'if'
    if cantidad_pedido > 0:
        print(f"{nombre:<25} | {cantidad_pedido} unidades")

print("=============================================")