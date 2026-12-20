# Lista de verificación antes de entregar

Unidad 4.d del temario. Aplica a los ejercicios del semestre y al proyecto final.

Recorrer esta lista antes de cada entrega. No es burocracia: cada punto corresponde a
un error que efectivamente ocurre y que las actividades de esta carpeta reproducen.

> **Recorrida para el proyecto «Inseguridad alimentaria de los hogares en México, 2024»**
> el 18 de diciembre de 2026. Bajo cada punto, en cursiva, la evidencia o lo pendiente.

---

## 1. El cuaderno corre

- [x] **Reiniciar el kernel y ejecutar todo de principio a fin.** Un cuaderno que
      depende del orden en que se ejecutaron las celdas no es reproducible, aunque en
      pantalla se vea bien. En Jupyter: *Kernel → Restart & Run All*.

  → *Los cuatro cuadernos corrieron con Restart & Run All en un clon limpio del repositorio (18 dic.), con un entorno nuevo; los resultados son idénticos byte por byte a los del proyecto original.*
- [x] Ninguna celda depende de una variable que se definió y luego se borró de una
      celda que ya no existe.

  → *Cubierto por la prueba en el clon limpio.*
- [x] Las rutas de datos son **relativas** (`../Clase_04_DatosPanel/wage_panel.csv`),
      nunca absolutas (`/Users/mi-nombre/Escritorio/...`).

  → *Todas se construyen desde `RAIZ` (la carpeta del repositorio) con `pathlib`.*
- [x] Los datos que el cuaderno necesita están en el repositorio, o el cuaderno los
      descarga con código.

  → *Microdatos de la ENIGH 2024: los baja `codigo/descargar_datos.py` (probado en el clon limpio). Tabulados del INEGI: versionados en `datos/referencia_inegi/`.*

## 2. El ambiente está declarado

- [x] `requirements.txt` incluye las bibliotecas usadas, con versión.

  → *8 paquetes con `==`, tomados de `pip freeze` del entorno de trabajo.*
- [ ] La versión de Python está anotada.

  → *Python 3.11.9. **Pendiente:** anotarla en el README (sábado).*
- [x] Si hay aleatoriedad, la **semilla está fija y declarada en el texto**, no sólo en
      el código. Usar `np.random.default_rng(semilla)`, no `np.random.seed()`
      (ver `Semilla_Y_Reproducibilidad.ipynb`).

  → *No aplica: ningún cuaderno usa números aleatorios (errores agrupados analíticos, sin bootstrap). Se declara así en el README.*

## 3. Los datos son los que se cree

- [ ] `N` reportado coincide con el `N` que el modelo usó de verdad. `statsmodels`
      elimina faltantes **sin avisar** (BUG 02).

  → *91,414 hogares en la base y 91,408 en la muestra de estimación; cada cuaderno imprime `N`.*
- [x] Los faltantes están contados y reportados, no descartados en silencio.

  → *6 hogares con ingreso ≤ 0, contados en `02_descriptivo` §1. Los vacíos de la regla de pase del cuestionario se tratan como «no» y se documenta por qué (`01_datos` §3).*
- [x] Las variables categóricas están codificadas **explícitamente**, nombrando la
      categoría que vale 1. Nunca con `pd.factorize`, `cat.codes` ni `LabelEncoder`
      sobre una variable cuyo signo se va a interpretar (BUG 03).

  → *Cada dummy nombra la categoría que vale 1 (`01_datos` §6); escolaridad con base 01–03. `cat.codes` sólo se usa para los grupos de UPM, que no son regresores.*
- [x] Al comparar dos modelos, ambos se estimaron sobre **la misma muestra**.

  → *Logit, probit, MPL, logit y probit ordenados: la misma muestra de 91,408 hogares.*

## 4. El estimador es el que se quería

- [x] Ninguna variable dummy está incluida junto con todas sus categorías y la
      constante. Revisar el **número de condición** de la matriz de regresores: si es
      del orden de 10¹⁶, hay colinealidad perfecta (BUG 01).

  → *Rango completo (13 de 13) y número de condición impresos en `02_descriptivo` §5. El logit ordenado va sin constante porque los umbrales la absorben.*
- [x] Los errores estándar están al **nivel de agrupamiento** correcto, que es el
      nivel al que se asignó el tratamiento o al que se repite la observación.

  → *Agrupados por UPM, la unidad primaria de muestreo de la ENIGH.*
- [x] Los efectos marginales de un modelo no lineal están **promediados (AME)** si es
      eso lo que se reporta, y el texto dice cuál de los dos es (CASO 2).

  → *Se reportan AME (cambio discreto para las dummies), y el texto lo dice.*
- [x] Los coeficientes de un modelo con dependiente en logaritmos se interpretan con
      `exp(b) − 1` cuando el regresor es discreto (CASO 4).

  → *No aplica: la dependiente es ordinal o binaria. El ingreso en logaritmos es un regresor y su AME se traduce a un aumento de 10 % (`cuadro2c_ingreso_10pct.csv`).*
- [x] No se comparan `R²` entre modelos con **distinta variable dependiente** (CASO 3).

  → *No se comparan R² ni pseudo R² entre modelos.*

## 5. Hay al menos una verificación independiente

Al menos **una** de éstas, y decir en el texto cuál se hizo:

- [x] El resultado se contrasta contra un **número publicado** (artículo original).

  → *21 cifras del INEGI (Pobreza multidimensional 2024); diferencia máxima de 0.014 pp (`01_datos` §5).*
- [x] El mismo objeto se calcula por **dos vías independientes** que deben coincidir
      (por ejemplo: DiD por medias y por regresión).

  → *Logit ordenado: verosimilitud propia con `scipy` contra `OrderedModel`; AME analíticos contra diferencias finitas (`04_verificacion` §2).*
- [x] Se comprueba una **identidad matemática** que el objeto debe cumplir:

  → *Cinco identidades: las probabilidades suman 1 y están en (0, 1), los AME suman 0, el gradiente analítico coincide con el numérico y la media de p̂ es igual a la media de y en el logit con constante (`04_verificacion` §3).*

| Objeto | Propiedad comprobable |
|---|---|
| Variable centrada por grupo | media cero dentro de cada grupo |
| Residuales de MCO con constante | suman cero; ortogonales a los regresores |
| Probabilidades ajustadas de logit/probit | dentro de (0, 1) |
| Matriz de proyección | simétrica e idempotente |
| Pesos de control sintético | no negativos y suman uno |
| Descomposición sesgo-varianza | error de prueba = sesgo² + varianza + σ² |

## 6. Los signos y las magnitudes tienen sentido

- [x] **Antes de estimar** se anotó qué signo espera la teoría para cada coeficiente
      de interés. Los signos estimados se comparan contra esa lista.

  → *Ficha §5; comparación en `cuadro3_signos.csv`.*
- [x] Las magnitudes son plausibles en las unidades de los datos. Una elasticidad de
      47 o una probabilidad de 1.3 son señales de error, no hallazgos.

  → *Los AME están entre 0 y 9 pp en valor absoluto; todas las probabilidades predichas están dentro de (0, 1).*
- [x] Si un resultado contradice la literatura, el trabajo lo dice explícitamente y
      ofrece una explicación, en lugar de presentarlo sin comentario.

  → *El signo de «hay menores de 18» (contrario al esperado, con intervalo que incluye el cero) se discute en `02_descriptivo` §6; la región sur y el supuesto de líneas paralelas, en `03_modelos` §4.*

## 7. El uso de IA está documentado

- [ ] El trabajo declara **en qué se usó** un asistente de IA: escribir código,
      depurar, redactar, buscar referencias.

  → **Pendiente:** sección del README (sábado).
- [ ] **Toda cita bibliográfica fue verificada contra la fuente real.** Los modelos
      generativos producen referencias inexistentes con formato impecable: autores
      reales, revista real, título verosímil, año plausible, y el artículo no existe.
      Hay que abrir cada una.

  → **Pendiente:** abrir cada referencia del README antes de citarla (sábado).
- [ ] Ningún resultado numérico proviene de un modelo generativo. Los números salen de
      correr código sobre datos.

  → **Pendiente de confirmar el sábado:** cada cifra del README debe rastrearse a un archivo de `resultados/` (ver el registro de hallazgos del plan).
- [ ] El alumno **puede explicar cada línea** del código que entrega. Si no puede
      explicarla, no la entrega.

  → **Pendiente (lo confirma la autora):** repasar las preguntas «para defender» de cada cuaderno.

---

## El criterio de fondo

La pregunta de verificación no es **«¿corrió?»** sino **«¿tiene la propiedad que
debía tener?»**.

Las cuatro actividades de `02_Depurar` corren sin un solo mensaje de error y las
cuatro entregan números equivocados. Los cuatro casos de
`04_Verificar_resultados/Errores_Que_No_Fallan.ipynb` son código correcto, con el error
en lo que se reporta. Ninguno de los ocho lo señala una herramienta.

**La responsabilidad del resultado es de quien lo firma.** Un asistente de IA es un
buen programador y no es economista: no sabe qué signo espera la teoría, ni a qué
nivel se agrupan los errores estándar en este diseño, ni si el control que le pedimos
es un confusor o un mediador. Eso es lo que se estudia en el resto del curso, y es lo
que esta unidad pide poner a trabajar.
