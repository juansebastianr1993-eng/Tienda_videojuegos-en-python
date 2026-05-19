"""
SISTEMA DE GESTIÓN - TIENDA DE VIDEOJUEGOS

Ejercicio Integrador Python

Elaborado por: Juan sebastian restrepo y John Alexander Prieto

"""
 
# John :---------- DATOS INICIALES ----------
videojuegos = {
    "VG001": {
        "nombre": "FIFA 26",
        "plataforma": "PlayStation 5",
        "precio": 250000,
        "cantidad": 10
    },
    "VG002": {
        "nombre": "Zelda: Breath of the Wild",
        "plataforma": "Nintendo Switch",
        "precio": 220000,
        "cantidad": 5
    },
    "VG003": {
        "nombre": "Forza Horizon 5",
        "plataforma": "Xbox Series X",
        "precio": 210000,
        "cantidad": 8
    }
}
 
# John: Se agrega una liosta vacia/ Historial de ventas (lista de diccionarios)
historial_ventas = []
 
 
# John: Se agregan unas "FUNCIONES AUXILIARES"
 
def separador(titulo=""):
    """Imprime una línea decorativa con título opcional."""
    if titulo:
        print(f"\n{'='*10} {titulo.upper()} {'='*10}")
    else:
        print("=" * 35)
 
 
def formatear_precio(valor):
    """Formatea un número como precio en pesos colombianos."""
    return f"${valor:,.0f}".replace(",", ".")
 
 
def pausar():
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input("\nPresione Enter para continuar...")

  
# 1. John: AGREGAR VIDEOJUEGO
 
def agregar_videojuego(videojuegos):
    separador("Agregar Videojuego")
 
    codigo = input("Ingrese el código del videojuego (ej: VG004): ").strip().upper()
 
    if codigo in videojuegos:
        print(f"⚠  El código '{codigo}' ya existe. Use otro código.")
        pausar()
        return
 
    nombre = input("Nombre del videojuego: ").strip()
    if not nombre:
        print("⚠  El nombre no puede estar vacío.")
        pausar()
        return
 
    plataformas = ["PC", "PlayStation 5", "Xbox Series X", "Nintendo Switch"]
    print("Plataformas disponibles:")
    for i, p in enumerate(plataformas, 1):
        print(f"  {i}. {p}")
 
    opcion_plat = input("Seleccione el número de plataforma: ").strip()
    if not opcion_plat.isdigit() or not (1 <= int(opcion_plat) <= len(plataformas)):
        print("⚠  Opción de plataforma inválida.")
        pausar()
        return
    plataforma = plataformas[int(opcion_plat) - 1]
 
    try:
        precio = float(input("Precio (COP): ").strip())
        if precio <= 0:
            raise ValueError
    except ValueError:
        print("⚠  El precio debe ser un número mayor que cero.")
        pausar()
        return
 
    try:
        cantidad = int(input("Cantidad en inventario: ").strip())
        if cantidad <= 0:
            raise ValueError
    except ValueError:
        print("⚠  La cantidad debe ser un entero mayor que cero.")
        pausar()
        return
 
    videojuegos[codigo] = {
        "nombre": nombre,
        "plataforma": plataforma,
        "precio": precio,
        "cantidad": cantidad
    }
 
    print(f"\n✓ Videojuego '{nombre}' agregado exitosamente con código {codigo}.")
    pausar()
 

# 2. John: MOSTRAR INVENTARIO
 
def mostrar_inventario(videojuegos):
    separador("Inventario")
 
    if not videojuegos:
        print("No hay videojuegos registrados.")
        pausar()
        return
 
    # Lambda para construir la línea de cada juego
    linea = lambda cod, datos: (
        f"  Código   : {cod}\n"
        f"  Nombre   : {datos['nombre']}\n"
        f"  Plataforma: {datos['plataforma']}\n"
        f"  Precio   : {formatear_precio(datos['precio'])}\n"
        f"  Cantidad : {datos['cantidad']} unidades\n"
    )
 
    for codigo, datos in videojuegos.items():
        print(linea(codigo, datos))
        print("-" * 35)
 
    pausar()
 
 
# 3. John: BUSCAR VIDEOJUEGO POR CÓDIGO

def buscar_videojuego(videojuegos):
    separador("Buscar por Código")
 
    codigo = input("Ingrese el código a buscar: ").strip().upper()
 
    if codigo in videojuegos:
        datos = videojuegos[codigo]
        print(f"\n  Código    : {codigo}")
        print(f"  Nombre    : {datos['nombre']}")
        print(f"  Plataforma: {datos['plataforma']}")
        print(f"  Precio    : {formatear_precio(datos['precio'])}")
        print(f"  Cantidad  : {datos['cantidad']} unidades")
    else:
        print(f"⚠  No se encontró ningún videojuego con el código '{codigo}'.")
 
    pausar()
 
 
# 4. Juan: ACTUALIZAR PRECIO
 
def actualizar_precio(videojuegos):
    separador("Actualizar Precio")
 
    codigo = input("Ingrese el código del videojuego: ").strip().upper()
 
    if codigo not in videojuegos:
        print(f"⚠  El código '{codigo}' no existe.")
        pausar()
        return
 
    datos = videojuegos[codigo]
    print(f"  Juego   : {datos['nombre']}")
    print(f"  Precio actual: {formatear_precio(datos['precio'])}")
 
    try:
        nuevo_precio = float(input("Nuevo precio (COP): ").strip())
        if nuevo_precio <= 0:
            raise ValueError
    except ValueError:
        print("⚠  El precio debe ser un número mayor que cero.")
        pausar()
        return
 
    datos["precio"] = nuevo_precio
    print(f"✓ Precio actualizado a {formatear_precio(nuevo_precio)}.")
    pausar()
 
 
# 5. Juan: REGISTRAR VENTA
 
def registrar_venta(videojuegos):
    separador("Registrar Venta")
 
    codigo = input("Ingrese el código del videojuego: ").strip().upper()
 
    if codigo not in videojuegos:
        print(f"⚠  El código '{codigo}' no existe.")
        pausar()
        return
 
    datos = videojuegos[codigo]
 
    try:
        cantidad_venta = int(input("Ingrese la cantidad a vender: ").strip())
        if cantidad_venta <= 0:
            raise ValueError
    except ValueError:
        print("⚠  La cantidad debe ser un entero mayor que cero.")
        pausar()
        return
 
    if cantidad_venta > datos["cantidad"]:
        print(f"⚠  Stock insuficiente. Disponible: {datos['cantidad']} unidades.")
        pausar()
        return
 
    # Calcular total con posible descuento del 10%
    subtotal = datos["precio"] * cantidad_venta
    descuento = 0
    if subtotal > 500000:
        descuento = subtotal * 0.10
 
    total = subtotal - descuento
 
    # Actualizar inventario
    datos["cantidad"] -= cantidad_venta
 
    # Guardar en historial
    venta = {
        "codigo": codigo,
        "nombre": datos["nombre"],
        "cantidad": cantidad_venta,
        "precio_unitario": datos["precio"],
        "descuento": descuento,
        "total": total
    }
    historial_ventas.append(venta)
 
    # Mostramos la factura
    separador("Factura")
    print(f"  Juego           : {datos['nombre']}")
    print(f"  Plataforma      : {datos['plataforma']}")
    print(f"  Precio unitario : {formatear_precio(datos['precio'])}")
    print(f"  Cantidad        : {cantidad_venta}")
    print(f"  Subtotal        : {formatear_precio(subtotal)}")
    if descuento > 0:
        print(f"  Descuento (10%) : -{formatear_precio(descuento)}")
    print(f"  TOTAL           : {formatear_precio(total)}")
    print(f"\n  Stock restante  : {datos['cantidad']} unidades")
 
    pausar()
 
 
# 6. Juan: MOSTRAR ESTADÍSTICAS
 
def mostrar_estadisticas(videojuegos):
    separador("Estadísticas")
 
    if not videojuegos:
        print("No hay videojuegos registrados.")
        pausar()
        return
 
    total_registrados = len(videojuegos)
 
    # Lambdas para cálculos
    valor_stock     = lambda d: d["precio"] * d["cantidad"]
    valor_inventario = sum(map(valor_stock, videojuegos.values()))
 
    precios  = list(map(lambda d: d["precio"], videojuegos.values()))
    promedio = sum(precios) / len(precios)
 
    # Más costoso y mayor cantidad usando max con lambda
    cod_mas_caro   = max(videojuegos, key=lambda c: videojuegos[c]["precio"])
    cod_mas_stock  = max(videojuegos, key=lambda c: videojuegos[c]["cantidad"])
 
    print(f"  Total de videojuegos registrados : {total_registrados}")
    print(f"  Valor total del inventario       : {formatear_precio(valor_inventario)}")
    print(f"  Promedio de precios              : {formatear_precio(promedio)}")
    print(f"\n  Videojuego más costoso:")
    print(f"    [{cod_mas_caro}] {videojuegos[cod_mas_caro]['nombre']} "
          f"- {formatear_precio(videojuegos[cod_mas_caro]['precio'])}")
    print(f"\n  Mayor cantidad disponible:")
    print(f"    [{cod_mas_stock}] {videojuegos[cod_mas_stock]['nombre']} "
          f"- {videojuegos[cod_mas_stock]['cantidad']} unidades")
 
    # Videojuego más vendido
    if historial_ventas:
        # Agrupar ventas por código con un diccionario
        ventas_por_cod = {}
        for v in historial_ventas:
            ventas_por_cod[v["codigo"]] = ventas_por_cod.get(v["codigo"], 0) + v["cantidad"]
 
        cod_mas_vendido = max(ventas_por_cod, key=lambda c: ventas_por_cod[c])
        nombre_mv = videojuegos[cod_mas_vendido]["nombre"] if cod_mas_vendido in videojuegos else cod_mas_vendido
        print(f"\n  Videojuego más vendido:")
        print(f"    [{cod_mas_vendido}] {nombre_mv} - {ventas_por_cod[cod_mas_vendido]} unidades vendidas")
    else:
        print("\n  Aún no hay ventas registradas.")
 
    pausar()
 
 
# 7.Juan: ELIMINAR VIDEOJUEGO
 
def eliminar_videojuego(videojuegos):
    separador("Eliminar Videojuego")
 
    codigo = input("Ingrese el código del videojuego a eliminar: ").strip().upper()
 
    if codigo not in videojuegos:
        print(f"⚠  El código '{codigo}' no existe.")
        pausar()
        return
 
    nombre = videojuegos[codigo]["nombre"]
    confirmar = input(f"¿Está seguro de eliminar '{nombre}'? (s/n): ").strip().lower()
 
    if confirmar == "s":
        del videojuegos[codigo]
        print(f"✓ '{nombre}' eliminado del inventario.")
    else:
        print("Operación cancelada.")
 
    pausar()
 
 
#   EXTRAS
 
def buscar_por_plataforma(videojuegos):
    separador("Buscar por Plataforma")
 
    plataformas = ["PC", "PlayStation 5", "Xbox Series X", "Nintendo Switch"]
    for i, p in enumerate(plataformas, 1):
        print(f"  {i}. {p}")
 
    opcion = input("Seleccione plataforma: ").strip()
    if not opcion.isdigit() or not (1 <= int(opcion) <= len(plataformas)):
        print("⚠  Opción inválida.")
        pausar()
        return
 
    plataforma_buscada = plataformas[int(opcion) - 1]
 
    # Filtrar con lambda
    resultados = list(filter(lambda item: item[1]["plataforma"] == plataforma_buscada, videojuegos.items()))
 
    if resultados:
        print(f"\nJuegos para {plataforma_buscada}:")
        for cod, datos in resultados:
            print(f"  [{cod}] {datos['nombre']} - {formatear_precio(datos['precio'])} - {datos['cantidad']} uds")
    else:
        print(f"⚠  No hay juegos registrados para {plataforma_buscada}.")
 
    pausar()
 
 
def mostrar_inventario_bajo(videojuegos):
    separador("Inventario Bajo (< 3 unidades)")
 
    # Filtrar con lambda
    bajos = list(filter(lambda item: item[1]["cantidad"] < 3, videojuegos.items()))
 
    if bajos:
        print("⚠  Videojuegos con stock crítico:")
        for cod, datos in bajos:
            print(f"  [{cod}] {datos['nombre']} - {datos['cantidad']} unidad(es)")
    else:
        print("✓ Todos los videojuegos tienen stock suficiente.")
 
    pausar()
 
 
def mostrar_historial_ventas():
    separador("Historial de Ventas")
 
    if not historial_ventas:
        print("No hay ventas registradas.")
        pausar()
        return
 
    for i, v in enumerate(historial_ventas, 1):
        print(f"  Venta #{i}")
        print(f"    Código  : {v['codigo']}")
        print(f"    Juego   : {v['nombre']}")
        print(f"    Cantidad: {v['cantidad']}")
        print(f"    Total   : {formatear_precio(v['total'])}")
        if v["descuento"] > 0:
            print(f"    Descuento aplicado: {formatear_precio(v['descuento'])}")
        print()
 
    pausar()
 
 
#   Juan: se escriben todos los print del menu y opciones del menu.
#   MENÚ PRINCIPAL
def menu():
    while True:
        print("\n" + "=" * 35)
        print("     TIENDA DE VIDEOJUEGOS 🎮")
        print("=" * 35)
        print("  1. Agregar videojuego")
        print("  2. Mostrar inventario")
        print("  3. Buscar videojuego por código")
        print("  4. Actualizar precio")
        print("  5. Registrar venta")
        print("  6. Mostrar estadísticas")
        print("  7. Eliminar videojuego")
        print("  8. Buscar consola")
        print("  9. Inventario bajo (< 3 uds)")
        print(" 10. Historial de ventas")
        print("  0. Salir")
        print("=" * 35)
 
        opcion = input("Seleccione una opción: ").strip()
 
        if   opcion == "1": agregar_videojuego(videojuegos)
        elif opcion == "2": mostrar_inventario(videojuegos)
        elif opcion == "3": buscar_videojuego(videojuegos)
        elif opcion == "4": actualizar_precio(videojuegos)
        elif opcion == "5": registrar_venta(videojuegos)
        elif opcion == "6": mostrar_estadisticas(videojuegos)
        elif opcion == "7": eliminar_videojuego(videojuegos)
        elif opcion == "8": buscar_por_plataforma(videojuegos)
        elif opcion == "9": mostrar_inventario_bajo(videojuegos)
        elif opcion == "10": mostrar_historial_ventas()
        elif opcion == "0":
            print("\n¡Hasta luego! Cerrando la tienda...\n")
            break
        else:
            print("⚠  Opción no válida. Intente de nuevo.")
 
 
#   PUNTO DE ENTRADA
 
if __name__ == "__main__":
    menu()