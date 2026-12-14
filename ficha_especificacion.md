# Ficha de especificación — BORRADOR v0

**Proyecto final, Econometría I · Facultad de Ciencias, UNAM · 2027-I**
Molde: `Clase_15_CodigoAsistidoPorIA/01_Escribir_con_especificacion/ficha_especificacion.md`.

> Todo lo marcado **[confirmar]** se revisa el lunes 14 contra la *Descripción de la
> base de datos* de la ENIGH 2024 y la metodología de pobreza 2024 del INEGI. Ningún
> nombre de variable ni umbral se usa en el código sin haberlo confirmado ahí.

---

## 1. Pregunta empírica

En 2024, ¿cuánto mayor es la probabilidad de que un hogar mexicano tenga inseguridad
alimentaria moderada o severa cuando (a) hay menores de 18 años, (b) lo encabeza una
mujer o (c) vive en Chiapas, Guerrero u Oaxaca, a igual ingreso per cápita y tamaño de
localidad?

**Alcance:** descriptivo. Se reportan diferencias de probabilidad condicionales, no
efectos causales. El texto no usa «efecto de», «causa» ni «reduce».

## 2. Datos

| | |
|---|---|
| Fuente | INEGI, ENIGH 2024, microdatos ([catálogo](https://www.inegi.org.mx/rnm/index.php/catalog/1116)) |
| Tablas | `hogares` (reactivos de alimentación), `concentradohogar` (ingreso y características del hogar), `poblacion` (sólo si hace falta algo por persona) |
| Formato | [confirmar: CSV o DBF] en `datos/crudos/`, no versionado; lo baja `codigo/descargar_datos.py` |
| Llave de unión | `folioviv` + `foliohog` [confirmar] |
| Unidad de observación | hogar |
| N esperado | [se anota al leer los datos; se reporta cuántos hogares se pierden por faltantes] |

| Variable (rol) | Nombre en la ENIGH | Construcción | Unidades |
|---|---|---|---|
| Reactivos de acceso a la alimentación | [confirmar: serie de preguntas de la tabla `hogares`] | 1 = sí, 0 = no | — |
| Grado de inseguridad (dependiente) | se construye | ver sección 3 | 0, 1, 2, 3 |
| Insegura moderada o severa (dependiente binaria) | se construye | 1 si grado ≥ 2 | 0/1 |
| Hay menores de 18 | [confirmar] | 1 si hay al menos uno | 0/1 |
| Jefatura femenina | [confirmar: sexo de quien encabeza el hogar] | 1 = mujer | 0/1 |
| Región sur | entidad [confirmar: primeros dos dígitos de `folioviv`] | 1 si Chiapas (07), Guerrero (12) u Oaxaca (20) | 0/1 |
| Ingreso corriente per cápita | [confirmar: ingreso corriente trimestral] ÷ integrantes | logaritmo natural | ln(pesos de 2024 por persona, trimestral) |
| Tamaño del hogar | [confirmar] | número de integrantes | personas |
| Edad de quien encabeza | [confirmar] | — | años |
| Escolaridad de quien encabeza | [confirmar] | categorías explícitas, nombrando la base | categorías |
| Localidad rural | [confirmar: tamaño de localidad] | 1 si menos de 2,500 habitantes | 0/1 |
| Hay adultos de 65+ | [confirmar] | 1 si hay al menos uno | 0/1 |
| Diseño muestral | [confirmar: UPM, estrato, factor de expansión] | — | — |

## 3. Construcción de la variable dependiente

Se sigue la escala de seguridad alimentaria de la metodología oficial de pobreza
(CONEVAL, que aplica el INEGI desde 2025). El número de reactivos depende de si en el
hogar hay menores:

| Hogar | Reactivos | Seguridad | Leve | Moderada | Severa |
|---|:--:|:--:|:--:|:--:|:--:|
| Sin menores | 6 | 0 | [confirmar] | [confirmar] | [confirmar] |
| Con menores | 12 | 0 | [confirmar] | [confirmar] | [confirmar] |

Los cortes se copian de la metodología oficial, no de memoria. Se documenta en el
cuaderno qué documento y qué página se usó.

## 4. Modelo

Variable latente y observación por umbrales:

```
y*_i = b1·menores_i + b2·jefa_i + b3·sur_i + g·ln(ingreso_pc_i) + x_i'd + e_i
y_i  = j  si  mu_(j-1) < y*_i <= mu_j,   j = 0 (seguridad), 1 (leve), 2 (moderada), 3 (severa)
```

- **Estimador principal:** logit ordenado por máxima verosimilitud
  (`statsmodels.miscmodels.ordinal_model.OrderedModel`, `distr="logit"`), sin
  constante porque los umbrales la absorben.
- **Contraste obligatorio (la alternativa obvia):** logit binario sobre «moderada o
  severa». Robustez: probit binario, probit ordenado y MPL (este último sólo para
  comparar, señalando sus límites).
- **Muestra:** la misma en todos los modelos. Los faltantes se cuentan y se reportan.
- **Ponderación:** los porcentajes descriptivos y la verificación 1 usan el factor de
  expansión. Los modelos se estiman sin ponderar, con los controles del diseño; el
  README lo declara y lo justifica.
- **Errores estándar:** agrupados por UPM, la unidad primaria de muestreo de la ENIGH:
  los hogares de una misma UPM comparten choques no observados. Si `OrderedModel` no
  acepta `cov_type="cluster"`, bootstrap por UPM con semilla fija
  (`np.random.default_rng(SEMILLA)`), declarada en el README.

## 5. Signos esperados (anotados antes de estimar)

| Variable | Signo esperado sobre la severidad | Razón |
|---|:--:|---|
| Hay menores | + | más bocas con el mismo ingreso; más reactivos en la escala |
| Jefatura femenina | + | menor ingreso laboral y redes de apoyo distintas |
| Región sur | + | mayor pobreza y menor acceso a mercados |
| ln(ingreso per cápita) | − | mayor capacidad de compra |
| Tamaño del hogar | + | dado el ingreso per cápita, efecto ambiguo; se espera leve + |
| Escolaridad de quien encabeza | − | mejor manejo del gasto y mejores empleos |
| Localidad rural | ambiguo | más pobreza, pero también autoconsumo |
| Hay adultos de 65+ | ambiguo | más dependientes, pero reciben pensión |

## 6. Qué se reporta

1. Distribución ponderada del grado de inseguridad: nacional, por tipo de hogar y por
   las tres entidades del sur frente al resto.
2. Cuadro de coeficientes del logit ordenado con errores agrupados, N, log-verosimilitud
   y umbrales.
3. **AME** (no MEM) de cada variable de interés sobre P(moderada o severa) y sobre cada
   categoría, en puntos porcentuales, con intervalo al 95 %. Se calculan a mano, como en
   `Clase_07` (`OrderedResults` no tiene `get_margeff()`); los intervalos, por método
   delta o bootstrap [decidir el jueves].
4. Prueba de razón de verosimilitudes para la significancia conjunta de la región.
5. AME del logit binario y del probit binario junto a los del ordenado.
6. Revisión informal del supuesto de líneas paralelas: coeficientes de logits binarios
   a distintos cortes.

## 7. Verificación

1. **Contraste con número publicado:** reconstruir la carencia por acceso a la
   alimentación con el factor de expansión, **por persona**, y compararla con el
   14.4 % nacional de 2024 publicado por el INEGI [confirmar la cifra en el sitio del
   INEGI y su definición exacta]. Se reporta la diferencia en puntos porcentuales y su
   causa probable.
2. **Dos implementaciones:** log-verosimilitud del logit ordenado programada a mano y
   maximizada con `scipy.optimize`, contra `OrderedModel`. Tolerancia declarada: 1e-4
   en coeficientes y umbrales.
3. **Identidades:** las probabilidades predichas de cada hogar suman 1 y están en
   (0, 1); los AME de cada variable suman 0 entre las cuatro categorías.

## 8. Qué NO hay que hacer

- No eliminar faltantes en silencio (`statsmodels` lo hace sin avisar: BUG 02).
- No codificar categóricas con `pd.factorize`, `cat.codes` ni `LabelEncoder` (BUG 03).
- No incluir todas las categorías de una dummy junto con los umbrales o una constante
  (BUG 01): revisar el número de condición.
- No interpretar coeficientes del logit como efectos marginales.
- No usar lenguaje causal.
- No reportar ninguna cifra que no salga de un archivo en `resultados/`.
