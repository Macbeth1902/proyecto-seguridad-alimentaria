# Inseguridad alimentaria de los hogares en México, 2024: composición del hogar, jefatura y región

**Econometría I — Facultad de Ciencias, UNAM · Semestre 2027-I**

**Equipo:** Rebeca Macbeth Tilihuit Ortigoza (trabajo individual)

---

## Pregunta empírica

> En 2024, ¿cuánto mayor es la probabilidad de que un hogar mexicano tenga
> inseguridad alimentaria moderada o severa cuando hay menores de 18 años, cuando lo
> encabeza una mujer o cuando vive en Chiapas, Guerrero u Oaxaca, a igual ingreso per
> cápita y tamaño de localidad?
>
> Trabajo **descriptivo**: los resultados son diferencias de probabilidad
> condicionales, no efectos causales.

## Datos

| | |
|---|---|
| Fuente | INEGI, Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024, [microdatos](https://www.inegi.org.mx/rnm/index.php/catalog/1116) |
| Archivo | `datos/crudos/hogares.csv`, `concentradohogar.csv` y `poblacion.csv` (no versionados; los baja `codigo/descargar_datos.py`). Cifras publicadas de referencia en `datos/referencia_inegi/` |
| Unidad de observación | hogar |
| N | [número] |
| Periodo | 2024 (corte transversal) |

| Variable | Significado | Unidades |
|---|---|---|
| | | |

Los microdatos no se versionan por tamaño (`poblacion.csv` pesa unos 90 MB). Para
obtenerlos, desde la raíz del repositorio:

```bash
python codigo/descargar_datos.py
```

## Modelo y estimador

> [La ecuación. Qué estimador y por qué. A qué nivel se agrupan los errores estándar
> y por qué a ése. Si el modelo es no lineal, qué efecto marginal se reporta —AME o
> MEM— y por qué.]

## Estrategia de identificación

> [El supuesto que hace creíble la interpretación causal, enunciado de manera que se
> pueda discutir. Qué lo pondría en duda. Qué evidencia se ofrece a su favor.
>
> Si el trabajo es descriptivo, decirlo aquí explícitamente y evitar lenguaje causal
> en el resto del documento. Un trabajo descriptivo honesto vale más que uno causal
> sin identificación.]

## Resultados principales

> [Dos o tres afirmaciones empíricas, cada una con su magnitud, sus unidades y su
> margen de error. No una tabla de regresión sin traducir.]

## Verificación

> [Cuál de las tres se hizo, y su resultado:
>  - contraste contra un número publicado: [cuál, qué tan cerca quedó]
>  - dos implementaciones independientes que coinciden: [cuáles, a qué tolerancia]
>  - identidad matemática comprobada: [cuál, qué valor dio]
>
> Este apartado es obligatorio.]

## Cómo reproducir

```bash
git clone [url]
cd [carpeta]
pip install -r requirements.txt
python codigo/descargar_datos.py
```

Después, ejecutar en este orden:

1. `codigo/[cuaderno_1].ipynb` — [qué hace, qué produce]
2. `codigo/[cuaderno_2].ipynb` — [qué hace, qué produce]

Los cuadros y figuras se escriben en `resultados/`.

**Semilla aleatoria:** [número]. **Tiempo de ejecución:** [aproximado].

## Declaración del uso de inteligencia artificial

> [En qué se usó: escribir código, depurar, redactar, buscar referencias, ninguna.
>
> Confirmación de que toda referencia bibliográfica fue verificada contra la fuente
> real, y que ningún resultado numérico proviene de un modelo generativo.]

Lista de verificación de `05_Reproducibilidad/lista_de_verificacion.md`: **recorrida y
adjunta**.

## Contribuciones

| Integrante | Qué hizo |
|---|---|
| Rebeca Macbeth Tilihuit Ortigoza | [limpieza de datos, estimación principal, verificación] |

## Referencias

> [Sólo las que se consultaron de verdad. Cada una verificada contra la fuente.]
