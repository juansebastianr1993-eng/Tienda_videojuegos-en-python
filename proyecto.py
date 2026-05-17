# ============================================================
#   SISTEMA DE GESTIÓN - TIENDA DE VIDEOJUEGOS
#   
#   Proyecto elaborado por: John Alexander Prieto y Juan Sebastián Restrepo
# ============================================================


# ── FUNCIÓN 1: AGREGAR VIDEOJUEGO ────────────────────────────
# Recibe el diccionario de videojuegos como parámetro.
# Solicita los datos del nuevo juego y los valida antes de guardarlos.
def agregar_videojuego(videojuegos):
    print("\n=== Agregar videojuego ===")

    # Convertimos el código a mayúsculas para estandarizar (ej. vg001 → VG001)
    codigo = input("Ingrese código: ").upper().strip()

    # Validación: el código no puede estar vacío
    if not codigo:
        print("El código no puede estar vacío.")
        return

    # Validación: no se permiten códigos duplicados en el diccionario
    if codigo in videojuegos:
        print("El código ya existe. No se puede agregar.")
        return

    nombre = input("Ingrese nombre: ").strip()

    # Validación: el nombre no puede estar vacío
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    plataforma = input("Ingrese plataforma (PC, PlayStation, Xbox, Nintendo): ").strip()

    # Validación: la plataforma no puede estar vacía
    if not plataforma:
        print("La plataforma no puede estar vacía.")
        return

    # Usamos try/except para capturar el caso en que el usuario
    # ingrese letras en lugar de números para precio o cantidad
    try:
        precio = float(input("Ingrese precio: ").strip())
        cantidad = int(input("Ingrese cantidad: ").strip())
    except ValueError:
        print("Precio y cantidad deben ser números válidos.")
        return

    # Validación: precio y cantidad deben ser mayores a cero
    if precio <= 0 or cantidad <= 0:
        print("El precio y la cantidad deben ser mayores a cero.")
        return

    # Guardamos el videojuego como un diccionario anidado dentro del principal
    videojuegos[codigo] = {
        "nombre": nombre,
        "plataforma": plataforma,
        "precio": precio,
        "cantidad": cantidad
    }
    print(f"Videojuego {codigo} agregado correctamente.")


# ── FUNCIÓN 2: MOSTRAR INVENTARIO ────────────────────────────
# Recorre el diccionario con un ciclo for e imprime cada videojuego.
def mostrar_inventario(videojuegos):
    print("\n=== Inventario de videojuegos ===")

    # Verificamos que el inventario no esté vacío antes de recorrerlo
    if not videojuegos:
        print("No hay videojuegos registrados.")
        return

    # Iteramos sobre cada par clave-valor del diccionario
    for codigo, datos in videojuegos.items():
        print(f"Código: {codigo}")
        print(f"  Nombre: {datos['nombre']}")
        print(f"  Plataforma: {datos['plataforma']}")
        # Formateamos el precio con 2 decimales usando f-string
        print(f"  Precio: ${datos['precio']:.2f}")
        print(f"  Cantidad: {datos['cantidad']}")

        # Alerta visual si el stock es bajo (menos de 3 unidades)
        if datos["cantidad"] < 3:
            print("  ⚠ STOCK BAJO")

        print("-----------------------------")

    # Mostramos el total de productos al final del inventario
    print(f"Total de productos: {len(videojuegos)}")


# ── FUNCIÓN 3: BUSCAR VIDEOJUEGO POR CÓDIGO ──────────────────
# Verifica si el código existe en el diccionario y muestra sus datos.
def buscar_videojuego(videojuegos):
    print("\n=== Buscar videojuego por código ===")
    codigo = input("Ingrese código: ").upper().strip()

    # El operador 'in' busca la clave en el diccionario de forma eficiente
    if codigo in videojuegos:
        datos = videojuegos[codigo]
        print(f"Código: {codigo}")
        print(f"Nombre: {datos['nombre']}")
        print(f"Plataforma: {datos['plataforma']}")
        print(f"Precio: ${datos['precio']:.2f}")
        print(f"Cantidad: {datos['cantidad']}")
    else:
        print("Videojuego no encontrado.")


# ── FUNCIÓN 4: ACTUALIZAR PRECIO ─────────────────────────────
# Permite modificar el precio de un videojuego existente.
def actualizar_precio(videojuegos):
    print("\n=== Actualizar precio ===")
    codigo = input("Ingrese código: ").upper().strip()

    # Verificamos que el código exista antes de intentar modificarlo
    if codigo not in videojuegos:
        print("Videojuego no encontrado.")
        return

    # Mostramos el precio actual como referencia para el usuario
    print(f"Precio actual: ${videojuegos[codigo]['precio']:.2f}")

    try:
        nuevo_precio = float(input("Ingrese nuevo precio: ").strip())
    except ValueError:
        print("Precio inválido.")
        return

    # Validación: el nuevo precio debe ser positivo
    if nuevo_precio <= 0:
        print("El precio debe ser mayor a cero.")
        return

    # Actualizamos directamente el valor dentro del diccionario anidado
    videojuegos[codigo]["precio"] = nuevo_precio
    print(f"Precio del videojuego {codigo} actualizado a ${nuevo_precio:.2f}.")


# ── FUNCIÓN 5: REGISTRAR VENTA ───────────────────────────────
# Procesa una venta: valida stock, aplica descuento si corresponde,
# genera la factura y guarda el registro en el historial.
def registrar_venta(videojuegos, historial_ventas):
    print("\n=== Registrar venta ===")
    codigo = input("Ingrese código del videojuego: ").upper().strip()

    # El videojuego debe existir en el inventario
    if codigo not in videojuegos:
        print("Videojuego no existe.")
        return

    try:
        cantidad_vender = int(input("Ingrese cantidad a vender: ").strip())
    except ValueError:
        print("Cantidad inválida.")
        return

    # La cantidad a vender debe ser mayor a cero
    if cantidad_vender <= 0:
        print("La cantidad a vender debe ser mayor a cero.")
        return

    videojuego = videojuegos[codigo]

    # Validación de stock: no se puede vender más de lo disponible
    if cantidad_vender > videojuego["cantidad"]:
        print("Inventario insuficiente.")
        return

    # Calculamos el subtotal antes de aplicar cualquier descuento
    precio_unitario = videojuego["precio"]
    subtotal = precio_unitario * cantidad_vender
    descuento = 0

    # Reto adicional: se aplica 10% de descuento si la venta supera $500.000
    if subtotal > 500000:
        descuento = subtotal * 0.10

    total = subtotal - descuento

    # Descontamos las unidades vendidas del inventario
    videojuego["cantidad"] -= cantidad_vender

    # Mostramos la factura de la venta
    print("\nFactura")
    print("-------")
    print(f"Juego: {videojuego['nombre']}")
    print(f"Precio unitario: ${precio_unitario:.2f}")
    print(f"Cantidad: {cantidad_vender}")
    print(f"Subtotal: ${subtotal:.2f}")
    if descuento > 0:
        print(f"Descuento aplicado (10%): ${descuento:.2f}")
    print(f"Total: ${total:.2f}")

    # Guardamos el registro en la lista de historial para consultas futuras.
    # Incluimos precio_unitario para poder hacer reportes más detallados.
    historial_ventas.append({
        "codigo": codigo,
        "nombre": videojuego["nombre"],
        "cantidad": cantidad_vender,
        "precio_unitario": precio_unitario,
        "total": total
    })


# ── FUNCIÓN 6: MOSTRAR ESTADÍSTICAS ──────────────────────────
# Calcula y muestra métricas del inventario y del historial de ventas.
# Usa funciones integradas de Python: sum(), max(), len().
def mostrar_estadisticas(videojuegos, historial_ventas):
    print("\n=== Estadísticas ===")

    if not videojuegos:
        print("No hay datos para calcular estadísticas.")
        return

    # Contamos el total de productos distintos en el inventario
    total_juegos = len(videojuegos)

    # Calculamos el valor total multiplicando precio × cantidad de cada juego
    valor_total_inventario = sum(
        item["precio"] * item["cantidad"] for item in videojuegos.values()
    )

    # Usamos max() con una función lambda para encontrar el más costoso
    mas_costoso = max(videojuegos.items(), key=lambda x: x[1]["precio"])

    # Usamos max() con lambda para encontrar el de mayor stock
    mayor_cantidad = max(videojuegos.items(), key=lambda x: x[1]["cantidad"])

    # El promedio se calcula sumando todos los precios y dividiendo por el total
    promedio_precio = sum(
        item["precio"] for item in videojuegos.values()
    ) / total_juegos

    print(f"Total de videojuegos registrados: {total_juegos}")
    print(f"Valor total del inventario: ${valor_total_inventario:.2f}")
    print(f"Videojuego más costoso: {mas_costoso[0]} - {mas_costoso[1]['nombre']} (${mas_costoso[1]['precio']:.2f})")
    print(f"Mayor cantidad disponible: {mayor_cantidad[0]} - {mayor_cantidad[1]['nombre']} ({mayor_cantidad[1]['cantidad']} unidades)")
    print(f"Promedio de precios: ${promedio_precio:.2f}")

    # Reto adicional: videojuego más vendido, calculado desde el historial
    if historial_ventas:
        # Acumulamos las unidades vendidas por código usando un diccionario
        ventas_por_codigo = {}
        for venta in historial_ventas:
            cod = venta["codigo"]
            # Si el código ya existe sumamos; si no, iniciamos en 0 con .get()
            ventas_por_codigo[cod] = ventas_por_codigo.get(cod, 0) + venta["cantidad"]

        # Obtenemos el código con más unidades vendidas.
        # Verificamos que ventas_por_codigo no esté vacío antes de llamar a max(),
        # ya que max() sobre un diccionario vacío lanza un ValueError.
        if ventas_por_codigo:
            mas_vendido = max(ventas_por_codigo, key=ventas_por_codigo.get) # type: ignore
            nombre_mv = videojuegos[mas_vendido]["nombre"] if mas_vendido in videojuegos else mas_vendido
            print(f"Videojuego más vendido: {mas_vendido} - {nombre_mv} ({ventas_por_codigo[mas_vendido]} unidades)")
        else:
            print("No hay datos de ventas suficientes para determinar el más vendido.")

# ── FUNCIÓN 7: ELIMINAR VIDEOJUEGO ───────────────────────────
# Elimina un videojuego del diccionario por su código,
# pidiendo confirmación al usuario antes de proceder.
def eliminar_videojuego(videojuegos):
    print("\n=== Eliminar videojuego ===")
    codigo = input("Ingrese código: ").upper().strip()

    if codigo not in videojuegos:
        print("Videojuego no encontrado.")
        return

    # Mostramos el nombre antes de pedir confirmación para evitar errores
    nombre = videojuegos[codigo]["nombre"]
    confirmacion = input(f"¿Desea eliminar '{nombre}'? (s/n): ").strip().lower()

    if confirmacion == "s":
        # del elimina la clave y su valor del diccionario
        del videojuegos[codigo]
        print(f"Videojuego {codigo} eliminado.")
    else:
        print("Eliminación cancelada.")


# ── FUNCIÓN 8: BUSCAR POR PLATAFORMA (reto adicional) ────────
# Filtra el inventario mostrando solo los juegos de una plataforma dada.
def buscar_por_plataforma(videojuegos):
    print("\n=== Buscar por plataforma ===")
    plataforma = input("Ingrese plataforma a buscar: ").strip()

    # Comprensión de diccionario para filtrar resultados.
    # .lower() permite que la búsqueda no distinga mayúsculas/minúsculas.
    resultados = {
        c: d for c, d in videojuegos.items()
        if plataforma.lower() in d["plataforma"].lower()
    }

    if not resultados:
        print(f"No se encontraron juegos para '{plataforma}'.")
        return

    for codigo, datos in resultados.items():
        print(f"[{codigo}] {datos['nombre']} - ${datos['precio']:.2f} - Stock: {datos['cantidad']}")


# ── FUNCIÓN 9: HISTORIAL DE VENTAS (reto adicional) ──────────
# Recorre la lista de ventas y muestra cada registro con su total.
def mostrar_historial(historial_ventas):
    print("\n=== Historial de ventas ===")

    if not historial_ventas:
        print("Aún no se han registrado ventas.")
        return

    # enumerate() nos da el índice y el elemento a la vez, empezando en 1
    for i, venta in enumerate(historial_ventas, 1):
        print(f"{i}. [{venta['codigo']}] {venta['nombre']} - "
              f"Cant: {venta['cantidad']} - Total: ${venta['total']:.2f}")

    # sum() con una expresión generadora suma todos los totales de la lista
    total_recaudado = sum(v["total"] for v in historial_ventas)
    print(f"\nTotal recaudado: ${total_recaudado:.2f}")


# ── FUNCIÓN MENÚ PRINCIPAL ───────────────────────────────────
# Contiene los datos iniciales y el ciclo while que mantiene
# el programa activo hasta que el usuario elija salir.
def menu():

    # Diccionario principal con los datos de prueba iniciales.
    # Cada clave es un código único; el valor es otro diccionario con los detalles.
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

    # Lista donde se acumularán todas las ventas registradas en la sesión
    historial_ventas = []

    # El ciclo while mantiene el menú visible hasta que el usuario elija salir
    while True:
        print("\n===== TIENDA DE VIDEOJUEGOS =====")
        print("1. Agregar videojuego")
        print("2. Mostrar inventario")
        print("3. Buscar videojuego por código")
        print("4. Actualizar precio")
        print("5. Registrar venta")
        print("6. Mostrar estadísticas")
        print("7. Eliminar videojuego")
        print("--- Extras ---")
        print("8. Buscar por plataforma")
        print("9. Ver historial de ventas")
        print("0. Salir")

        opcion = input("Seleccione una opción: ").strip()

        # Condicionales para enrutar cada opción a su función correspondiente
        if opcion == "1":
            agregar_videojuego(videojuegos)
        elif opcion == "2":
            mostrar_inventario(videojuegos)
        elif opcion == "3":
            buscar_videojuego(videojuegos)
        elif opcion == "4":
            actualizar_precio(videojuegos)
        elif opcion == "5":
            registrar_venta(videojuegos, historial_ventas)
        elif opcion == "6":
            # Pasamos también el historial para calcular el juego más vendido
            mostrar_estadisticas(videojuegos, historial_ventas)
        elif opcion == "7":
            eliminar_videojuego(videojuegos)
        elif opcion == "8":
            buscar_por_plataforma(videojuegos)
        elif opcion == "9":
            mostrar_historial(historial_ventas)
        elif opcion == "0":
            print("Saliendo del programa. ¡Gracias!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


# ── PUNTO DE ENTRADA ─────────────────────────────────────────
# Esta condición asegura que menu() solo se ejecute cuando
# corremos este archivo directamente, no si lo importamos desde otro módulo.
if __name__ == "__main__":
    menu()
