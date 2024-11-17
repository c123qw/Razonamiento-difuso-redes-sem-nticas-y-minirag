# Practica 2 - SBC

# Práctica 2: Razonamiento Difuso hacia Atrás  
**Sistemas Basados en Conocimiento 2024/25**

Este proyecto implementa un sistema de razonamiento hacia atrás con **lógica difusa** basado en reglas, desarrollado en **Python** y ejecutado desde la terminal. El objetivo es evaluar consultas sobre una base de conocimiento dada y determinar si se cumplen, con un grado de verdad asociado.

## Requisitos

- **Base de conocimiento** en formato texto con reglas del tipo: `consecuente :- antecedente1, antecedente2 [grado_de_verdad]`.
- Motor de inferencia para evaluar consultas mediante razonamiento hacia atrás.
- Interfaz de terminal usando **click** para recibir consultas del usuario y gestionar la base de conocimiento.
- Gestionado con **git** y ejecutable en entornos **Linux**.

## Funcionalidades

- **Consultas sobre la base de conocimiento**: `consulta?`
- **Añadir hechos en tiempo real**: `add hecho [0.8]`
- **Visualizar la base de conocimiento**: `print`


# Estudiantes:
- **Ignacio Ramirez**
- **Carlos Mantilla** 



# Práctica 3: Gestión de Redes Semánticas

**Sistemas Basados en Conocimiento 2024/25 (1C)**  
**Fecha de entrega:** 17 de noviembre de 2024, 23:55  

---

## Descripción General

Esta práctica consiste en implementar un sistema en Python que permita gestionar redes semánticas y realizar consultas sobre relaciones entre entidades. El sistema utilizará un subconjunto simplificado de RDF y SPARQL, y deberá permitir cargar una red de conocimiento desde un archivo y realizar consultas interactivas o mediante scripts.

---

## Objetivos

- Implementar un motor para cargar redes semánticas desde un archivo.
- Permitir consultas sobre la base de conocimiento utilizando una versión simplificada de SPARQL.
- Crear una aplicación de terminal para interactuar con la base de conocimiento.

---

## Requisitos

1. **Lenguaje y herramientas:**  
   - Desarrollado en Python.  
   - Ejecutable en un entorno Linux equivalente al laboratorio (Python estándar y `uv`).  
   - Gestionado mediante **Git**.

2. **Base de Conocimiento (BC):**  
   - Formato basado en tripletas RDF con la estructura:
     ```turtle
     sujeto predicado objeto ;
            predicado2 objeto2 ;
            predicado3 "valor3" .
     ```
   - Atributos literales entre comillas dobles (`"valor3"`).  
   - Espacios y comentarios (`#`) serán ignorados.

3. **Sintaxis simplificada:**  
   - Uso de prefijos como `q<n-grupo>` para entidades y `t<n-grupo>` para relaciones.  
   - Compatible con elementos de **Wikidata** (`wd:` y `wdt:`).

4. **Interfaz interactiva:**  
   - Comandos desde la terminal o cargados desde scripts.  
   - Salida estructurada en tablas o grafos.  

---

## Funcionalidad Mínima

1. **Línea de comandos:**  
   - Permitir especificar uno o varios archivos de base de conocimiento.

2. **Interfaz interactiva:**  
   - Admite comandos como `select`, `load`, y `draw`.

3. **Consultas SPARQL básicas:**  
   - Permitir consultas sobre tripletas RDF.  
   - Mostrar resultados en formato tabla.

---

## Funcionalidad Adicional

1. **Cargar y guardar datos:**  
   - `load` para cargar nuevas bases de conocimiento en tiempo real.  
   - `save` para exportar la BC modificada.  

2. **Añadir nuevos hechos:**  
   - `add` para añadir afirmaciones directamente desde la terminal.

3. **Visualizar como grafo:**  
   - Generar imágenes PNG con **NetworkX** y **matplotlib** mediante el comando `draw`.

4. **Propiedades equivalentes:**  
   - Reconocer propiedades equivalentes (`wdt:P1628`) en consultas entre bases de conocimiento.

---

## Ejemplo de Consulta

Archivo de comandos (`comandos.txt`):
```shell
load base_conocimiento_2.ttl
select ?item where {
    ?item t0:aficionado q0:LOTR .
}
draw "lotr.png"
