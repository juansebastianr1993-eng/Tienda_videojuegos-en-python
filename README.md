# 🎮 Sistema de Gestión — Tienda de Videojuegos

Ejercicio integrador en Python que simula el sistema de administración de inventario y ventas de una tienda de videojuegos, desarrollado completamente en consola.

**Elaborado por:** Juan Sebastián Restrepo y John Alexander Prieto

---
## 📋 Descripción del Ejercicio

El programa permite gestionar un catálogo de videojuegos almacenado en un diccionario de Python. A través de un menú interactivo, el usuario puede agregar productos, consultar el inventario, registrar ventas con factura, ver estadísticas y más. El objetivo es practicar los fundamentos esenciales del lenguaje Python en un contexto realista.

---
## 🗂️ Estructura del Proyecto

```
proyecto.py   ← Archivo principal del programa
README.md     ← Este archivo
.gitignore    ← Archivos excluidos del repositorio
```

---
## 🧱 Conceptos de Python Aplicados

| Concepto | Uso en el programa |
|---|---|
| Variables | Almacenamiento de códigos, precios, cantidades y totales |
| Diccionarios anidados | Estructura principal del inventario (`videojuegos`) |
| Listas | Historial de ventas (`historial_ventas`) |
| Funciones con parámetros | Una función por cada opción del menú |
| Condicionales (`if/elif/else`) | Validaciones, descuentos, alertas de stock y enrutamiento del menú |
| Ciclo `while` | Bucle principal del menú, activo hasta que el usuario elige salir |
| Ciclo `for` | Recorrido del inventario, historial y acumulado de ventas por código |
| `try/except` | Captura de errores al ingresar precios o cantidades no numéricas |
| `lambda` | Cálculo de valor de stock, filtrado y criterio de ordenamiento en `max()` |
| `map()` | Extracción de precios y cálculo del valor de inventario |
| `filter()` | Filtrado de videojuegos por plataforma e inventario bajo |
| `enumerate()` | Numeración de plataformas, historial de ventas y listas de opciones |
| F-strings | Presentación formateada de precios, tablas y facturas |

---
## 📦 Estructura de Datos

Cada videojuego se almacena como un diccionario anidado dentro del diccionario principal, declarado como variable global:

```python
videojuegos = {
    "VG001": {
        "nombre": "FIFA 26",
        "plataforma": "PlayStation 5",
        "precio": 250000,
        "cantidad": 10
    }
}
```

Las ventas se acumulan en una lista global. Cada registro incluye el descuento aplicado para mostrarlo en el historial:

```python
historial_ventas = [
    {
        "codigo": "VG001",
        "nombre": "FIFA 26",
        "cantidad": 2,
        "precio_unitario": 250000,
        "descuento": 0,
        "total": 500000
    }
]
```

---
## 🛠️ Funciones Implementadas

### Funciones auxiliares

| Función | Descripción |
|---|---|
| `separador(titulo="")` | Imprime una línea decorativa con título opcional en mayúsculas |
| `formatear_precio(valor)` | Devuelve un precio formateado en pesos colombianos (ej. `$250.000`) |
| `pausar()` | Pausa la ejecución hasta que el usuario presione Enter |

### Funciones obligatorias

| Función | Autor | Descripción |
|---|---|---|
| `agregar_videojuego(videojuegos)` | John | Solicita y valida los datos del juego; lo agrega al inventario si pasa todas las validaciones |
| `mostrar_inventario(videojuegos)` | John | Muestra todos los videojuegos usando una `lambda` para construir cada línea |
| `buscar_videojuego(videojuegos)` | John | Busca y muestra la ficha completa de un videojuego por código |
| `actualizar_precio(videojuegos)` | Juan | Muestra el precio actual y permite actualizarlo con validación |
| `registrar_venta(videojuegos)` | Juan | Procesa la venta, descuenta el stock, aplica descuento si aplica y genera factura |
| `mostrar_estadisticas(videojuegos)` | Juan | Calcula métricas del inventario con `map` y `lambda`; muestra el juego más vendido |
| `eliminar_videojuego(videojuegos)` | Juan | Elimina un videojuego del inventario pidiendo confirmación previa |
| `menu()` | Juan | Bucle `while` principal que muestra el menú y enruta cada opción a su función |

### Funciones de retos adicionales

| Función | Descripción |
|---|---|
| `buscar_por_plataforma(videojuegos)` | Filtra videojuegos por plataforma usando `filter()` con menú numerado |
| `mostrar_inventario_bajo(videojuegos)` | Lista los juegos con menos de 3 unidades usando `filter()` con `lambda` |
| `mostrar_historial_ventas()` | Muestra todas las ventas numeradas, incluyendo descuentos aplicados |

---

## 🖥️ Menú Principal

```
===================================
     TIENDA DE VIDEOJUEGOS 🎮
===================================
  1. Agregar videojuego
  2. Mostrar inventario
  3. Buscar videojuego por código
  4. Actualizar precio
  5. Registrar venta
  6. Mostrar estadísticas
  7. Eliminar videojuego
  8. Buscar consola
  9. Inventario bajo (< 3 uds)
 10. Historial de ventas
  0. Salir
===================================
```

---

## ✅ Validaciones Implementadas

- **Código único:** no se puede registrar un videojuego con un código ya existente.
- **Campos obligatorios:** el nombre no puede quedar vacío.
- **Plataforma por menú:** se selecciona con número para evitar errores de escritura.
- **Precio y cantidad positivos:** se usa `try/except ValueError` y se verifica que sean mayores a cero.
- **Stock suficiente:** una venta no se procesa si la cantidad pedida supera el inventario disponible.
- **Existencia del código:** búsqueda, venta, actualización y eliminación verifican que el código exista.
- **Confirmación de eliminación:** se solicita `(s/n)` antes de borrar un videojuego.
- **Estadísticas sin ventas:** si no hay ventas registradas, informa al usuario en lugar de fallar.

---

## 🧾 Ejemplo de Factura

```
========== FACTURA ==========
  Juego           : FIFA 26
  Plataforma      : PlayStation 5
  Precio unitario : $250.000
  Cantidad        : 3
  Subtotal        : $750.000
  Descuento (10%) : -$75.000
  TOTAL           : $675.000

  Stock restante  : 7 unidades
```

> El descuento del 10% se aplica automáticamente cuando el subtotal supera $500.000.

---

## 📊 Estadísticas Disponibles

- Total de videojuegos registrados en el inventario
- Valor total del inventario (precio × cantidad, calculado con `map` y `lambda`)
- Promedio de precios de todos los juegos
- Videojuego más costoso (usando `max()` con `lambda`)
- Videojuego con mayor stock disponible (usando `max()` con `lambda`)
- Videojuego más vendido (calculado desde el historial de ventas)

---

## 🚀 Cómo Ejecutar

**Requisito:** Python 3.6 o superior (no requiere librerías externas).

```bash
python proyecto.py
```

---

## 🎯 Datos Iniciales de Prueba

El programa inicia con tres videojuegos precargados para facilitar las pruebas:

| Código | Nombre | Plataforma | Precio | Stock |
|---|---|---|---|---|
| VG001 | FIFA 26 | PlayStation 5 | $250.000 | 10 |
| VG002 | Zelda: Breath of the Wild | Nintendo Switch | $220.000 | 5 |
| VG003 | Forza Horizon 5 | Xbox Series X | $210.000 | 8 |

---

## 🏆 Retos Adicionales Completados

- [x] Buscar videojuegos por plataforma (con menú numerado y `filter`)
- [x] Mostrar videojuegos con inventario bajo — cantidad < 3 (con `filter` y `lambda`)
- [x] Descuento del 10% en ventas mayores a $500.000
- [x] Historial de ventas en lista con descuento por registro
- [x] Videojuego más vendido en estadísticas

---

