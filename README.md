# ☕ Coffee Calculator

Calculadora de pedidos de café por consola, escrita en Python. Permite elegir el tipo de café, el tamaño, el tipo de cliente y la cantidad, aplica el descuento que corresponde y muestra un recibo con el descuento y el total a pagar.

## Tabla de contenido

- [Características](#características)
- [Requisitos](#requisitos)
- [Instalación y ejecución](#instalación-y-ejecución)
- [Uso](#uso)
- [Reglas de negocio](#reglas-de-negocio)
- [Estructura del código](#estructura-del-código)
- [Manejo de errores](#manejo-de-errores)
- [Control de versiones](#control-de-versiones)
- [Autores](#autores)

## Características

- Tres tipos de café: tinto, capuchino y latte.
- Tres tamaños con precio proporcional: pequeño, mediano y grande.
- Descuentos automáticos para estudiantes y clientes VIP.
- Recibo con el resumen del pedido y montos con formato de moneda.
- Validación de producto, tamaño y cantidad, con mensajes de error claros.
- Ciclo interactivo para registrar varios pedidos seguidos.
- Sin dependencias externas.

## Requisitos

- Python **3.10 o superior** (el código usa `match` / `case`, disponible desde la 3.10).

Para comprobar la versión instalada:

```bash
python --version
```

## Instalación y ejecución

1. Clona o descarga el repositorio:

   ```bash
   git clone <url-del-repositorio>
   cd <git>
   ```

2. Ejecuta el programa:

   ```bash
   calculadora.py
   ```

## Uso

Al iniciar, el programa muestra las instrucciones y pide, en orden, estos datos:

| Dato | Valores aceptados |
|------|-------------------|
| Tipo de café | `1` tinto, `2` capuchino, `3` latte |
| Tamaño | `s` (pequeño), `m` (mediano), `l` (grande) |
| Tipo de cliente | `student`, `vip` o cualquier otro texto |
| Cantidad | Número entero mayor que 0 |

Después de cada pedido se muestra el recibo y se pregunta si se desea terminar: escribe `1` para salir o cualquier otra cosa para registrar un nuevo pedido.

### Ejemplo 1: estudiante

```text
enter the coffee type: 2
enter the size of your order: m
enter the customer type: student
enter the quantity: 2
=== order ===
product  : 2
size     : m
quantity : 2
discount : $1,300
total    : $11,700
```

Cálculo: `5000 × 1.3 × 2 = 13000` de subtotal, menos 10 % de descuento (`1300`) = `11700`.

### Ejemplo 2: cliente VIP con subtotal alto

```text
enter the coffee type: 3
enter the size of your order: l
enter the customer type: vip
enter the quantity: 3
=== order ===
product  : 3
size     : l
quantity : 3
discount : $5,280
total    : $21,120
```

Cálculo: `5500 × 1.6 × 3 = 26400` de subtotal, menos 20 % de descuento (`5280`) = `21120`.

### Ejemplo 3: error de validación

```text
enter the coffee type: 9
enter the size of your order: m
enter the customer type: vip
enter the quantity: 1
Error: Unknown product
```

Si hay un error, el programa lo muestra y vuelve a pedir los datos del pedido.

## Reglas de negocio

### Precio base por producto

| Código | Producto | Precio base |
|--------|----------|-------------|
| `1` | Tinto | $2,000 |
| `2` | Capuchino | $5,000 |
| `3` | Latte | $5,500 |

### Factor por tamaño

| Tamaño | Factor |
|--------|--------|
| `s` | 1.0 |
| `m` | 1.3 |
| `l` | 1.6 |

El tamaño no distingue entre mayúsculas y minúsculas (`M` y `m` son equivalentes).

### Descuentos

| Tipo de cliente | Condición | Descuento |
|-----------------|-----------|-----------|
| `student` | Siempre | 10 % |
| `vip` | Subtotal ≥ $20,000 | 20 % |
| `vip` | Subtotal < $20,000 | 15 % |
| Cualquier otro | — | 0 % |

El tipo de cliente tampoco distingue entre mayúsculas y minúsculas.

### Fórmula del total

```text
subtotal      = precio_base × factor_tamaño × cantidad
descuento     = subtotal × tasa_descuento
base_gravable = subtotal − descuento
total         = base_gravable
```

El total se redondea al peso más cercano.

## Estructura del código

| Función | Responsabilidad |
|---------|-----------------|
| `base_price(product)` | Devuelve el precio base del producto. Lanza `ValueError` si el código no existe. |
| `size_factor(size)` | Devuelve el factor del tamaño. Lanza `ValueError` si el tamaño no existe. |
| `discount_rate(customer_type, subtotal)` | Devuelve la tasa de descuento según el tipo de cliente y el subtotal. |
| `format_price(amount)` | Da formato de moneda a un monto, por ejemplo `$12,500`. |
| `print_receipt(...)` | Imprime el resumen del pedido: producto, tamaño, cantidad, descuento y total. |
| `calculate(...)` | Valida la cantidad y calcula subtotal, descuento, base gravable y total. |
| `main()` | Ciclo interactivo: muestra las instrucciones, pide los datos e imprime el recibo. |

## Manejo de errores

| Situación | Resultado |
|-----------|-----------|
| Código de producto desconocido | `Error: Unknown product` |
| Tamaño desconocido | `Error: Unknown size` |
| Cantidad menor o igual a 0 | `Error: Quantity must be greater than 0` |

Los tres casos lanzan un `ValueError` que se captura en `main()`, se muestra al usuario y reinicia el pedido.

## Control de versiones

El proyecto usa [Git](https://git-scm.com/). El desarrollo se hace sobre la rama `main`.

### Historial de commits

| Commit | Fecha | Mensaje |
|--------|-------|---------|
| `e53b029` | 14-dic-2026 17:10 | Primera version del proyecto |
| `646cfcb` | 14-dic-2026 17:17 | Se agrega una nueva funcionalidad |
| `c178477` (`HEAD`) | 14-dic-2026 17:33 | Agrega función print_receipt para mostrar el resumen del pedido |

Para consultarlo:

```bash
git log --oneline           # lista resumida de commits
git show c178477            # detalle de un commit
git diff e53b029 c178477    # diferencias entre la primera versión y la actual
```

## Autores

**Alejandro Tovar**

**Diana Carolina Rengifo Vasquez**