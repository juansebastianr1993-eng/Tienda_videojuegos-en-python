# 🎮 Sistema de Gestión — Tienda de Videojuegos

Ejercicio integrador en Python que simula el sistema de administración de inventario y ventas de una tienda de videojuegos, desarrollado completamente en consola.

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
| Funciones con parámetros | Una función por cada opción del menú; reciben `videojuegos` e `historial_ventas` |
| Condicionales (`if/elif/else`) | Validaciones, descuentos, alertas de stock y enrutamiento del menú |
| Ciclo `while` | Bucle principal del menú, activo hasta que el usuario elige salir |
| Ciclo `for` | Recorrido del inventario, historial y acumulado de ventas por código |
| `try/except` | Captura de errores al ingresar precios o cantidades no numéricas |
| `lambda` | Criterio de ordenamiento en `max()` para estadísticas |
| F-strings | Presentación formateada de precios, tablas y facturas |
| Comprensión de diccionario | Filtrado de videojuegos por plataforma |
| `enumerate()` | Numeración del historial de ventas |

---

## 📦 Estructura de Datos

Cada videojuego se almacena como un diccionario anidado dentro del diccionario principal:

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

Las ventas se acumulan en una lista. Cada registro incluye el precio unitario para facilitar reportes futuros:

```python
historial_ventas = [
    {
        "codigo": "VG001",
        "nombre": "FIFA 26",
        "cantidad": 2,
        "precio_unitario": 250000,
        "total": 500000
    }
]
```

---

## 🛠️ Funciones Implementadas

### Funciones obligatorias

| Función | Descripción |
|---|---|
| `agregar_videojuego(videojuegos)` | Solicita y valida los datos del juego; lo agrega al inventario si pasa todas las validaciones |
| `mostrar_inventario(videojuegos)` | Muestra todos los videojuegos con alerta `⚠ STOCK BAJO` si hay menos de 3 unidades |
| `buscar_videojuego(videojuegos)` | Busca y muestra la ficha completa de un videojuego por código |
| `actualizar_precio(videojuegos)` | Muestra el precio actual y permite actualizarlo con validación |
| `registrar_venta(videojuegos, historial_ventas)` | Procesa la venta, descuenta el stock, aplica descuento si aplica y genera factura |
| `mostrar_estadisticas(videojuegos, historial_ventas)` | Calcula métricas del inventario y determina el videojuego más vendido |
| `eliminar_videojuego(videojuegos)` | Elimina un videojuego pidiendo confirmación previa |
| `menu()` | Contiene los datos iniciales y el bucle `while` principal del programa |

### Funciones de retos adicionales

| Función | Descripción |
|---|---|
| `buscar_por_plataforma(videojuegos)` | Filtra videojuegos por plataforma con búsqueda parcial sin distinguir mayúsculas |
| `mostrar_historial(historial_ventas)` | Lista todas las ventas numeradas y muestra el total recaudado acumulado |

---

## 🖥️ Menú Principal

```
===== TIENDA DE VIDEOJUEGOS =====
1. Agregar videojuego
2. Mostrar inventario
3. Buscar videojuego por código
4. Actualizar precio
5. Registrar venta
6. Mostrar estadísticas
7. Eliminar videojuego
--- Extras ---
8. Buscar por plataforma
9. Ver historial de ventas
0. Salir
```

---

## ✅ Validaciones Implementadas

- **Código único:** no se puede registrar un videojuego con un código ya existente.
- **Campos obligatorios:** nombre y plataforma no pueden quedar vacíos.
- **Precio y cantidad positivos:** se rechazan valores menores o iguales a cero.
- **Entradas numéricas:** se usa `try/except ValueError` para capturar texto donde se espera un número.
- **Stock suficiente:** una venta no se procesa si la cantidad pedida supera el inventario disponible.
- **Existencia del código:** búsqueda, venta, actualización y eliminación verifican que el código exista.
- **Confirmación de eliminación:** se solicita `(s/n)` antes de borrar un videojuego.
- **Protección de `max()` vacío:** antes de calcular el juego más vendido se verifica que el diccionario de ventas no esté vacío, evitando un `ValueError`.

---

## 🧾 Ejemplo de Factura

```
Factura
-------
Juego: FIFA 26
Precio unitario: $250000.00
Cantidad: 3
Subtotal: $750000.00
Descuento aplicado (10%): $75000.00
Total: $675000.00
```

> El descuento del 10% se aplica automáticamente cuando el subtotal supera $500.000.

---

## 📊 Estadísticas Disponibles

- Total de videojuegos registrados en el inventario
- Valor total del inventario (precio × cantidad por cada juego)
- Promedio de precios de todos los juegos
- Videojuego más costoso
- Videojuego con mayor stock disponible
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

- [x] Buscar videojuegos por plataforma
- [x] Mostrar videojuegos con inventario bajo (cantidad < 3) — integrado en `mostrar_inventario`
- [x] Descuento del 10% en ventas mayores a $500.000
- [x] Historial de ventas en lista con total recaudado
- [x] Videojuego más vendido en estadísticas

---

## 🐛 Correcciones Aplicadas

- Se protegió la llamada a `max()` en `mostrar_estadisticas` con una validación previa del diccionario `ventas_por_codigo`, evitando un `ValueError` cuando no hay ventas registradas o el historial está vacío.
- Se agregó `precio_unitario` al registro de cada venta en el historial para permitir reportes más detallados.
- `mostrar_estadisticas` recibe ahora `historial_ventas` como segundo parámetro para poder calcular el juego más vendido.

---
