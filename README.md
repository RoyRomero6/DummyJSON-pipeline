# Creación de Dashboard en Power BI a partir de una API

Este proyecto consiste en la construcción de un **dashboard analítico en Power BI**
utilizando datos obtenidos desde una **API REST pública (DummyJSON)**, enfocado en
el análisis de ventas, productos, clientes y ratings.

Los datos son extraídos mediante la librería **Requests** en Python, consumiendo la
API DummyJSON y transformando la respuesta JSON en estructuras tabulares. Luego, se
utiliza **Pandas** para limpiar, estructurar y modelar la información en un
**modelo dimensional tipo estrella**, optimizado para análisis en Power BI.

Posteriormente, los datos transformados son cargados en una base de datos
**PostgreSQL**, desplegada en un contenedor **Docker**, utilizando la librería
**psycopg2** para la persistencia de datos.

Durante el desarrollo del proyecto, se utilizó **Prefect** de forma exploratoria
como prueba de orquestación (POC), permitiendo estructurar el flujo ETL como un
pipeline claro y modular.

Finalmente, Power BI se conecta directamente a PostgreSQL para la construcción de
un **dashboard ejecutivo de ventas**, con KPIs, filtros dinámicos, rankings y
análisis de productos mejor y peor calificados.

---

## Arquitectura del proyecto

El flujo de datos del proyecto sigue el siguiente proceso:

1. Extracción de datos desde la API DummyJSON mediante Python  
2. Transformación y modelado dimensional con Pandas  
3. Orquestación del flujo ETL utilizando Prefect (POC)  
4. Carga de datos en PostgreSQL (Docker)  
5. Consumo del modelo desde Power BI para visualización  

---
![Pipeline de datos](Imagenes/API.png)

## Objetivo del Dashboard

Analizar el comportamiento de las ventas a partir de un conjunto de datos
simulados (DummyJSON), permitiendo responder preguntas de negocio relacionadas con:

- Desempeño global de ventas
- Volumen de órdenes y unidades vendidas
- Comportamiento del descuento aplicado
- Calidad de los productos medida por **rating**
- Comparación entre productos, categorías y marcas
- Segmentación por cliente y género

El objetivo principal es **demostrar un flujo end-to-end de Data Engineering +
Business Intelligence**, desde la API hasta el dashboard final.

---

## Preguntas que responde el dashboard

- ¿Cuáles son las ventas totales del negocio?
- ¿Cuántas órdenes y clientes únicos existen?
- ¿Cuántas unidades se han vendido?
- ¿Cuál es el ticket promedio por orden?
- ¿Qué nivel promedio de descuento se está aplicando?
- ¿Qué productos tienen mejor y peor rating?
- ¿Qué categorías y marcas concentran más ventas?
- ¿Existen diferencias en el comportamiento por género del cliente?

---

## Alcance del proyecto

### Alcance actual

El proyecto cubre un **pipeline de datos completo**, incluyendo:

- Consumo automatizado de la API DummyJSON (Products, Users, Carts).
- Transformación y limpieza de datos con Pandas.
- Construcción de un modelo estrella:
  - **Tabla de hechos**: `dim_sales`
  - **Dimensiones**: producto, cliente y fecha
- Persistencia de datos en PostgreSQL desplegado en Docker.
- Orquestación del flujo ETL como prueba utilizando Prefect.
- Conexión directa de Power BI a PostgreSQL.
- Creación de un dashboard de una sola página con:
  - KPIs (tarjetas)
  - Rankings
  - Visualizaciones comparativas
  - Filtros interactivos
  - Parameter filter para métricas dinámicas

---

### Extensiones futuras

El diseño del proyecto permite su escalabilidad hacia:

- Implementación de cargas incrementales.
- Control de historificación de ventas.
- Migración a un Data Warehouse (Snowflake, BigQuery).
- Orquestación productiva con scheduling y alertas.
- Inclusión de métricas avanzadas (margen, CLTV).
- Dashboard multipágina con análisis detallado por producto.
- Análisis temporal real por fecha de venta.

---

## Valor del proyecto

Este proyecto demuestra habilidades prácticas en:

- Consumo de APIs REST  
- Modelado dimensional  
- Data Engineering con Python  
- Persistencia en bases de datos relacionales  
- Uso de Docker  
- Construcción de dashboards ejecutivos en Power BI  
- Creación de métricas analíticas con DAX  

---

## Proceso ETL / ELT

El proyecto utiliza un enfoque **ETL (Extract, Transform, Load)**.

### Extract
- Consumo de la API DummyJSON:
  - `/products`
  - `/users`
  - `/carts`
- Manejo de respuestas en formato JSON.
- Validación básica de la respuesta HTTP.

### Transform
- Conversión de JSON a DataFrames con Pandas.
- Limpieza y estandarización de columnas.
- Construcción del modelo estrella:
  - **Fact table**: ventas por carrito y producto
  - **Dimensiones**: producto, cliente y fecha
- Preparación de métricas listas para Power BI.

### Load
- Conexión a PostgreSQL mediante psycopg2.
- Inserción controlada de datos en tablas dimensionales.
- Validaciones de claves primarias.

### Orquestación (POC)
- Definición del pipeline ETL con Prefect.
- Separación lógica de tareas.
- Ejecución manual del flujo.

### Consumo analítico
- Conexión Power BI → PostgreSQL.
- Capa semántica sobre el modelo estrella.
- Creación de medidas DAX para KPIs.
- Uso de slicers y parameter filters.

---

## Capa analítica y consumo de datos

En Power BI se desarrolló:

- **Tarjetas KPI**
  - Total Sales
  - Total Orders
  - Customers
  - Total Units Sold
  - Average Ticket
  - Average Discount %
  - Average Product Rating

- **Visualizaciones**
  - Ventas por Producto
  - Ventas por Categoría
  - Ventas por Marca
  - Distribución por Género
  - Ranking de productos mejor calificados

- **Filtros**
  - Categoría
  - Marca
  - Género
  - Edad

- **Parameter Filter**
  - Cambio dinámico de métricas analizadas  

---

![Dashboard](Imagenes/DashBoard.png)

## Limitaciones del proyecto

- Datos simulados provenientes de DummyJSON.
- Una sola fecha de venta (sin análisis temporal real).
- Orquestación con Prefect implementada como POC.
- No se incluyen cargas incrementales.
- Dataset limitado por diseño de la API.

---

## Tecnologías utilizadas

- Lenguaje: Python  
- Extracción de datos: Requests  
- Transformación de datos: Pandas  
- Base de datos: PostgreSQL  
- Contenedores: Docker  
- Orquestación: Prefect (POC)  
- Visualización: Power BI  
- Modelado de datos: Modelo estrella  
- Métricas analíticas: DAX  
- Fuente de datos: DummyJSON API  

---

## Casos de uso del dashboard

- Proyectos de portafolio profesional.
- Demostración de habilidades en Data Engineering y BI.
- Simulación de análisis de ventas e-commerce.
- Diseño de de dashboards ejecutivos.
- Práctica de modelado dimensional.

---

## Próximos pasos del proyecto

- Implementar validaciones de calidad de datos.
- Incorporar análisis temporal real.
- Expandir el modelo con nuevas dimensiones.
- Publicar el dashboard en Power BI Service.

