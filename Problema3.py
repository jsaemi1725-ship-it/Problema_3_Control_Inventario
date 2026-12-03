# Nombre del estudiante: Jesús Orlando Pérez Portillo
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación - Código 213022
# Problema 3: Control de reabastecimiento de inventario

def calcular_reabastecimiento(matriz):
    """Calcula cuánto debe solicitarse para cada artículo."""
    resultados = []

    for articulo in matriz:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        if stock_actual < stock_minimo:
            cantidad_pedir = stock_minimo - stock_actual
        else:
            cantidad_pedir = 0

        resultados.append([codigo, nombre, cantidad_pedir])

    return resultados

# Matriz: [código, nombre, stock actual, stock mínimo requerido]
inventario = [
    ["A001", "Arroz", 8, 15],
    ["A002", "Aceite", 12, 10],
    ["A003", "Leche", 4, 12],
    ["A004", "Azúcar", 10, 10],
    ["A005", "Café", 3, 8]]

# Procesamiento y presentación de resultados
reabastecimiento = calcular_reabastecimiento(inventario)

print("REPORTE DE REABASTECIMIENTO")
print("---------------------------")

for registro in reabastecimiento:
    nombre = registro[1]
    cantidad = registro[2]
    print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad}")