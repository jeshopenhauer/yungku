# yungku
https://jeshopenhauer.github.io/yungku/
## Contexto

YUNGKU es una empresa china con sedes en **Dongguan (东莞)** y **Shenzhen (深圳)**.
Me han contratado (soy español) para **vender fixtures y utillajes (tooling)
en Europa**, con foco en equipos relacionados con **AOI** (Automated Optical
Inspection).

## Learning path (`ppt/learning_path.tex`)

Presentación Beamer en inglés intercalado con chino (XeLaTeX + `ctex`,
fuente Microsoft YaHei), dirigida a mi jefe. Dos partes:

### Parte 1 — Mi base de datos `clients.db` (ahora)

Objetivo: demostrar el valor de la base de datos que he construido y que con
ella puedo hacer **planes de marketing específicos para cada empresa**.

- `clients.db` (SQLite) tiene tablas por país: `suppliers_china` (40 830 filas),
  `suppliers_france` (29 731), `suppliers_poland` (12 106), `suppliers_japan`
  (8 411), `suppliers_other`, `suppliers_emiratos`, `suppliers_luxembourg`.
  Columnas: identificación, contacto (teléfono, email, `po_email`), dirección,
  ciudad y gasto en 90 días / 12 meses / 3 años.
- Slide con `ppt/client_data_overview.pdf` (esquema de la base de datos,
  generado desde `ppt/clients_database_schema_overview_beamer.tex`).
- Slide con `comparacion_dongguan.png` (generado por `analisis_dongguan.py`):
  YUNGKU (proveedor 345300, Shenzhen) frente a los 103 proveedores de Dongguan.
  YUNGKU queda en el puesto 15/104 en 3 años, 9/83 en 12 meses y 12/58 en 90
  días, por encima de la media en los tres periodos.
- Slide de **lo que necesito de la empresa** para empezar a vender:
  1. Un **email oficial de la empresa** (dominio de YUNGKU).
  2. **Contratos ya firmados de ejemplo**.
  3. **Precios de las máquinas**, **plazos de entrega** y condiciones
     comerciales (pago, garantía, envío…).

### Parte 2 — Fixtures y utillajes para AOI (más adelante)

Pendiente.

## Comparación de proveedores de Dongguan

Con Python y `matplotlib` instalados, ejecuta `python analisis_dongguan.py`.
El script lee `clients.db` en modo de solo lectura y crea
`comparacion_dongguan.png` junto al script. Compara el proveedor 15373 / 345300
de Shenzhen con los proveedores cuya ciudad contiene `Dongguan` (incluidas
variantes como `Dongguang`), sin distinguir mayúsculas.

Los proveedores duplicados se cuentan una sola vez. Para cada periodo se
excluyen los proveedores de Dongguan con gasto nulo o no positivo en ese
periodo; la media y la mediana corresponden a los restantes, sin incluir al
proveedor de Shenzhen. El gráfico incluye la posición del proveedor respecto
a ellos. La base no especifica la moneda ni permite determinar si un proveedor
tuvo facturación antes de los últimos tres años.
