# Inseguridad alimentaria de los hogares en México, 2024: composición del hogar, jefatura y región

**Econometría I — Facultad de Ciencias, UNAM · Semestre 2027-I**

**Equipo:** Rebeca Macbeth Tilihuit Ortigoza (trabajo individual)

---

## Pregunta empírica

> En 2024, ¿cuánto mayor es la probabilidad de que un hogar mexicano tenga inseguridad alimentaria moderada o severa cuando hay menores de 18 años, cuando lo encabeza una mujer o cuando vive en Chiapas, Guerrero u Oaxaca, a igual ingreso per cápita y tamaño de localidad?

> Trabajo **descriptivo**: Los resultados son diferencias de probabilidad condicionales, no efectos causales.

## Datos

| | |
|---|---|
| Fuente | INEGI, Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024, nueva serie, [microdatos](https://www.inegi.org.mx/rnm/index.php/catalog/1116) |
| Archivos | `datos/crudos/hogares.csv`, `concentradohogar.csv` y `poblacion.csv` (no versionados; los baja `codigo/descargar_datos.py`). Cifras publicadas de referencia en `datos/referencia_inegi/` |
| Unidad de observación | hogar |
| N | 91,414 hogares en la base; **91,408 en la muestra de estimación** (se excluyen 6 con ingreso corriente ≤ 0, para los que el logaritmo no está definido), en 10,569 unidades primarias de muestreo (UPM). |
| Periodo | 2024 (corte transversal) |

| Variable | Significado | Unidades |
|---|---|---|
| `ins_ali` | Grado de inseguridad alimentaria, escala oficial (CONEVAL, 3.ª ed., pp. 118–121): 0 seguridad, 1 leve, 2 moderada, 3 severa | categoría ordinal |
| `ic_ali` | 1 si la inseguridad es moderada o severa (`ins_ali` ≥ 2) | 0 / 1 |
| `id_men` | 1 si en el hogar vive algún integrante menor de 18 años (construido desde `poblacion`) | 0 / 1 |
| `jefa` | 1 si el hogar lo encabeza una mujer | 0 / 1 |
| `sur` | 1 si el hogar está en Chiapas, Guerrero u Oaxaca | 0 / 1 |
| `ln_ing_pc` | Logaritmo del ingreso corriente trimestral per cápita | ln(pesos de 2024 por persona) |
| `tot_integ` | Tamaño del hogar | personas |
| `edad_jefe` | Edad de quien encabeza el hogar | años |
| `rural` | 1 si la localidad tiene menos de 2,500 habitantes | 0 / 1 |
| `hay_65mas` | 1 si vive en el hogar algún adulto de 65 años o más | 0 / 1 |
| `esc_*` | Escolaridad de quien encabeza: primaria completa, secundaria, media superior, superior. Base: sin instrucción, preescolar o primaria incompleta | 0 / 1 |

Tres decisiones de construcción, documentadas en `ficha_especificacion.md` y en `codigo/01_datos.ipynb`:

- **Menores de 18.** La variable `menores` de `concentradohogar` cuenta integrantes de 11 años o menos, pero la escala oficial usa menores de 18. Se construyó desde `poblacion`; con la variable equivocada, 12,196 hogares con adolescentes se habrían clasificado como hogares sin menores.
- **Regla de pase del cuestionario.** Si el hogar no reporta ninguna experiencia en las preguntas 1 a 6, el cuestionario salta las preguntas 7 a 16. Esos vacíos son «no», no faltantes; tratarlos como faltantes habría eliminado 59,870 hogares, justo los que no reportan ninguna experiencia de inseguridad.
- **Pesos.** Los porcentajes descriptivos usan el factor de expansión del hogar; la verificación contra cifras oficiales, que son de personas, usa factor × integrantes.

Para obtener los microdatos, desde la raíz del repositorio:

```bash
python codigo/descargar_datos.py
```

## Modelo y estimador

El modelo principal es un **logit ordenado** para el grado de inseguridad del hogar *i*:

```
y*_i = b1·id_men_i + b2·jefa_i + b3·sur_i + g·ln_ing_pc_i + x_i'd + e_i,   e_i ~ logística
ins_ali_i = j   si   mu_j < y*_i <= mu_(j+1),   j = 0, 1, 2, 3
```

donde **x** incluye tamaño del hogar, edad y escolaridad de quien encabeza, localidad rural y presencia de adultos de 65+. No lleva constante: los tres umbrales μ la absorben.

- **Por qué este estimador.** La variable dependiente es ordinal: el logit ordenado usa los cuatro grados sin suponer que la distancia entre ellos es igual. La alternativa obvia, el **logit binario** sobre `ic_ali`, se estima también y resulta ser la estimación preferida para la región (ver Resultados). El MPL se reporta sólo como comparación: el 5.3 % de sus probabilidades ajustadas cae fuera de (0, 1).
- **Errores estándar agrupados por UPM.** La UPM es la unidad primaria de muestreo de la ENIGH: los hogares de una misma UPM se seleccionaron juntos y comparten choques no observados (mercado local, clima, servicios).
- **Efectos marginales promedio (AME).** Se reporta el AME, no el efecto en la media (MEM): las variables de interés son binarias y el «hogar promedio», con valores fraccionarios de esas dummies, no existe. Para las dummies, el AME es el cambio discreto de 0 a 1. Se reportan en puntos porcentuales (pp). Los errores de los AME del logit ordenado se obtienen por el método delta.
- **Pruebas.** Razón de verosimilitudes y Wald agrupado para la región (LR = 72.9; Wald = 36.4; p < 0.001) y la escolaridad (LR = 1,010.9 con 4 g. l.; p < 0.001), y una revisión informal del supuesto de líneas paralelas con logits binarios en cada corte (`resultados/cuadro6_razon_verosimilitudes.csv`, `cuadro7_lineas_paralelas.csv`).
- **Sin ponderar.** Los modelos no usan el factor de expansión: el objetivo es describir diferencias condicionales entre hogares, y los controles incluyen las variables con que se relaciona el diseño muestral (región, tipo de localidad). Los porcentajes descriptivos, que sí buscan representar a la población, se ponderan.

## Estrategia de identificación

**El trabajo es descriptivo.** Los AME son diferencias de probabilidad entre hogares que coinciden en ingreso, escolaridad, composición y tipo de localidad; no son efectos causales, y en este documento no se interpretan como tales.

Una lectura causal requeriría que, condicionando en los controles, la jefatura femenina, la presencia de menores o la región no estuvieran relacionadas con otros determinantes de la alimentación. Ese supuesto no es creíble aquí:

- **Jefatura femenina.** Se asocia con viudez, separación o migración del cónyuge, que también afectan los ingresos futuros y las redes de apoyo del hogar.
- **Ingreso.** Es endógeno (se decide junto con el trabajo y el consumo) y se mide con error. Controlar por él cambia el significado de las demás variables: sus AME son diferencias «a igual ingreso».
- **Medición.** La escala es autorreportada y se refiere a los últimos tres meses. Los hogares con menores responden 12 preguntas con cortes distintos a los 6 de los hogares sólo de adultos, así que parte de cualquier diferencia entre ellos puede venir de la escala misma.

**Limitaciones adicionales.** El ingreso per cápita es simple, sin las escalas de equivalencia ni los deflactores de la medición oficial. La región se definió antes de ver los datos y no se modificó, aunque Tabasco resultó la entidad con más inseguridad moderada o severa (26.9 % de los hogares, contra 16.1 % a 23.2 % en las tres entidades del sur; `resultados/cuadro_entidades_ic_ali.csv`).

## Resultados principales

![Grado de inseguridad alimentaria por tipo de hogar](resultados/figura1_grados_por_grupo.png)

En 2024, el 11.7 % de los hogares tenía inseguridad alimentaria moderada o severa (`cuadro1_distribucion_ins_ali.csv`). Las tres afirmaciones principales:

1. **A igual ingreso, escolaridad, composición y tipo de localidad, los hogares encabezados por una mujer tienen una probabilidad 3.3 pp mayor de inseguridad alimentaria moderada o severa** (IC 95 %: 2.8 a 3.8). La brecha sin controles es de 3.0 pp (13.7 % contra 10.7 %), así que no se explica por los controles incluidos. Es el resultado más robusto: su AME está entre 2.9 y 3.3 pp en los cuatro modelos, y su pendiente tiene el mismo signo en los tres cortes del modelo ordenado, algo mayor en el de severa (`cuadro2b_brechas_vs_ame.csv`, `cuadro8_ame_robustez.csv`,
   `cuadro7_lineas_paralelas.csv`).

2. **Las brechas sin controles de los hogares con menores de 18 (4.1 pp) y de los de Chiapas, Guerrero y Oaxaca (7.6 pp) dejan de distinguirse de cero al comparar hogares con el mismo ingreso y escolaridad.** En el logit binario, sus AME son de −0.4 pp (IC 95 %: −1.0 a 0.2) y 0.4 pp (IC 95 %: −0.6 a 1.4). Esas diferencias se asocian con desventajas de ingreso y escolaridad, no con la composición del hogar ni con la región en sí (`cuadro2b_brechas_vs_ame.csv`).
   - **Matiz para la región.** En el logit ordenado, el AME de la región sobre P(moderada o severa) es de 2.4 pp y sí es distinto de cero. La revisión de líneas paralelas muestra por qué: la pendiente de `sur` es 0.34 en el corte «leve o más», 0.04 en «moderada o más» y −0.19 en «severa». A igual ingreso, los hogares del sur se concentran en la inseguridad **leve**; el logit ordenado impone una sola pendiente y traslada ese efecto a los grados severos. Para la pregunta sobre inseguridad moderada o severa se usa el logit binario.
   - **Localidad rural.** La brecha cambia de signo: de +7.2 pp sin controles a −1.3 pp (IC 95 %: −1.9 a −0.7) con controles. Una hipótesis, que este análisis no permite comprobar, es el autoconsumo de alimentos en el campo.

3. **Un ingreso per cápita 10 % mayor se asocia con una probabilidad 0.79 pp menor de inseguridad alimentaria moderada o severa** (IC 95 %: −0.83 a −0.75), que es AME × ln(1.1) con un AME de −8.3 pp por unidad de logaritmo (`cuadro2c_ingreso_10pct.csv`).

**Lo que muestra el análisis y lo que se interpreta.** Lo que el análisis muestra son las diferencias de probabilidad anteriores, con sus intervalos. Que los menores consuman menos que los adultos, que haya apoyos alimentarios fuera del ingreso medido (como los desayunos escolares) o que en el campo haya autoconsumo son interpretaciones compatibles con los resultados, no conclusiones del análisis.

![Inseguridad moderada o severa por entidad](resultados/figura2_ic_ali_por_entidad.png)

![AME del logit ordenado por grado](resultados/figura3_ame_por_grado.png)

## Verificación

Se hicieron **las tres** verificaciones (`codigo/04_verificacion.ipynb`):

- **Contraste contra números publicados.** La construcción de la escala y de la carencia oficial reproduce 21 cifras del INEGI (Pobreza multidimensional 2024): el porcentaje de personas en cada grado de inseguridad y con limitación en el consumo, nacional y en Chiapas, Guerrero y Oaxaca, y la carencia nacional por acceso a la alimentación. La diferencia máxima es de 0.014 pp (Guerrero, seguridad alimentaria), unas 1,600 veces menor que la brecha de 22.5 pp entre Guerrero y el promedio nacional en ese indicador; su causa no se identificó. A nivel nacional la diferencia máxima es de 0.0006 pp, y en Chiapas y Oaxaca las cifras coinciden (`verificacion_1_cifras_publicadas.csv`, `verificacion_1_resumen.csv`).
- **Dos implementaciones independientes.** La log-verosimilitud del logit ordenado, programada a mano con gradiente analítico y maximizada con `scipy.optimize`, coincide con `statsmodels` (`OrderedModel`) en los parámetros (diferencia menor a 1e-8; tolerancia 1e-6), la log-verosimilitud (diferencia 0) y los errores estándar (diferencia relativa menor a 1e-5; tolerancia 1e-3). La comparación detectó que el optimizador BFGS de `statsmodels`, con su tolerancia por omisión, se detiene antes del máximo exacto: la implementación propia alcanzó una log-verosimilitud mayor. La distancia máxima de un coeficiente de `03_modelos` al máximo es 1.7 % de su error estándar, por lo que no cambia ninguna conclusión. Además, los AME analíticos coinciden con diferencias finitas de las predicciones de `statsmodels` (diferencia menor a 1e-8 pp) (`verificacion_2_implementaciones.csv`).
- **Identidades matemáticas.** Las probabilidades predichas suman 1 en cada hogar (error máximo 0) y están todas en (0, 1); los AME de cada variable suman cero entre los cuatro grados (máximo 3e-13 pp); el gradiente analítico coincide con el numérico (diferencia relativa 2e-8); y en el logit binario con constante la probabilidad media predicha es igual a la proporción observada (diferencia 6e-17) (`verificacion_3_identidades.csv`).

## Cómo reproducir

```bash
git clone https://github.com/Macbeth1902/proyecto-seguridad-alimentaria.git
cd proyecto-seguridad-alimentaria
python -m venv .venv
.venv\Scripts\activate          # en macOS o Linux: source .venv/bin/activate
pip install -r requirements.txt
python codigo/descargar_datos.py
```

Después, ejecutar en este orden, cada uno con *Restart & Run All*:

1. `codigo/01_datos.ipynb` — une las tablas, construye la escala de inseguridad, la carencia oficial y las variables explicativas; verificación 1 contra cifras del INEGI. Produce `datos/procesados/base_hogares.csv` y `resultados/verificacion_1_*.csv`.
2. `codigo/02_descriptivo.ipynb` — Cuadro 1, Figuras 1 y 2, y los modelos binarios (logit, probit, MPL) con AME. Produce `cuadro1` a `cuadro3`, `cuadro2b`, `cuadro2c`, `cuadro_entidades_ic_ali.csv` y las figuras 1 y 2.
3. `codigo/03_modelos.ipynb` — logit ordenado, AME por grado, pruebas de razón de verosimilitudes, revisión de líneas paralelas y robustez. Produce `cuadro4` a `cuadro8` y la Figura 3.
4. `codigo/04_verificacion.ipynb` — verificaciones 2 y 3. Produce `resultados/verificacion_2_implementaciones.csv` y `verificacion_3_identidades.csv`.

Los cuadros y figuras se escriben en `resultados/`. El proyecto se probó desde un clon limpio del repositorio con un entorno nuevo: los resultados regenerados son idénticos byte por byte a los versionados.

**Python:** 3.11.9. **Semilla aleatoria:** no aplica; ningún cuaderno usa números aleatorios. **Tiempo de ejecución:** 7 minutos con 23 segundos, de los cuales 2 minutos con 32 segundos correspondieron a la descarga de los datos (`descargar_datos.py`).

## Declaración del uso de inteligencia artificial

Para la elaboración de este proyecto, se utilizó de apoyo un asistente de IA (Claude, de Anthropic) para:

- **Ayudar a establecer un plan de trabajo para el proyecto** y proponer la pregunta y las fuentes de datos.
- **Escribir borradores de código** de los cuatro cuadernos y del script de descarga, que la autora ejecutó, revisó y puede explicar.
- **Depurar** (configuración de git y del entorno), ante el desconocimiento de la autora del uso y ejecución de git / github para un proyecto de mayor escala.
- **Revisar la redacción** de las interpretaciones y de este README. El borrador final (entregado para este proyecto) fue en su totalidad revisado y en ciertas partes reescrito por la autora.

Se declara que la IA cometió al menos un error relevante: al inicio, propuso que la escala oficial era la ELCSA de 16 reactivos. Sin embargo, esto se corrigió durante la lectura de la metodología del CONEVAL antes de comenzar a programar (la medición usa 6 o 12 reactivos). La elección del estimador, la decisión de no modificar la definición de región después de ver los datos y la interpretación de los resultados se discutieron y se aceptaron o corrigieron por la autora.

Todas las referencias se verificaron contra la fuente real. Ningún resultado numérico proviene de un modelo generativo: todas las cifras de este documento salen de los archivos de `resultados/`, generados por el código.

Por último, la lista de verificación de `05_Reproducibilidad/lista_de_verificacion.md` se encuentra **recorrida y adjunta** (`lista_de_verificacion.md`).

## Contribuciones

| Integrante | Qué hizo |
|---|---|
| Rebeca Macbeth Tilihuit Ortigoza | Trabajo individual: pregunta y ficha de especificación, obtención y limpieza de los datos, construcción de la escala, estimación, verificación, interpretación y redacción |

## Referencias

- CONEVAL (2019). *Metodología para la medición multidimensional de la pobreza en México*, 3.ª ed. Ciudad de México: Consejo Nacional de Evaluación de la Política de Desarrollo Social.
- INEGI (2025). *Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024. Nueva serie. Descripción de la base de datos*. Aguascalientes: INEGI.
- INEGI (2025). *Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024. Cuestionario de hogares y vivienda*. Aguascalientes: INEGI.
- INEGI (2025). *Pobreza multidimensional 2024. Tabulados predefinidos*. https://www.inegi.org.mx/desarrollosocial/pm/
- Oliva, B. (2026). Notas de Clase de Econometría I. Facultad de Ciencias, UNAM, caps. 7 y 8.
