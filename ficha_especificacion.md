# Ficha de especificación — v1

**Proyecto final, Econometría I · Facultad de Ciencias, UNAM · 2027-I**
Molde: `Clase_15_CodigoAsistidoPorIA/01_Escribir_con_especificacion/ficha_especificacion.md`.

> Nombres, cortes y reglas confirmados el 14 de diciembre de 2026 contra:
> (a) INEGI, *ENIGH 2024. Nueva serie. Descripción de la base de datos* (2025);
> (b) INEGI, *ENIGH 2024, cuestionario de hogares y vivienda*, sección IV;
> (c) CONEVAL, *Metodología para la medición multidimensional de la pobreza en
> México*, 3.ª ed. (2019), pp. 118–125.
> Los tres PDF están en `datos/crudos/` (no versionados).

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
| Fuente | INEGI, ENIGH 2024, nueva serie, microdatos |
| Tablas | `hogares.csv`, `concentradohogar.csv`, `poblacion.csv` en `datos/crudos/` |
| Lectura | `pd.read_csv(..., dtype=str)` para las llaves y claves con ceros a la izquierda (`folioviv`, `foliohog`, `entidad`, `upm`, `est_dis`, `educa_jefe`, `ubica_geo`) |
| Llave de unión | `folioviv` + `foliohog` (las dos tablas de hogar tienen un registro por hogar) |
| Unidad de observación | hogar |
| N | se reporta en `01_datos.ipynb` al leer cada tabla y después de cada unión y filtro |

### Variables

| Rol | Tabla | Variable(s) | Construcción |
|---|---|---|---|
| Escala, adultos (6) | hogares | `acc_alim4`, `acc_alim5`, `acc_alim6`, `acc_alim2`, `acc_alim7`, `acc_alim8` | 1 = sí; 2 = no; vacío = no (ver regla de pase) |
| Escala, menores (6 más) | hogares | `acc_alim11`, `acc_alim12`, `acc_alim13`, `acc_alim14`, `acc_alim15`, `acc_alim16` | igual |
| Consumo, 7 días | hogares | `alim17_1` … `alim17_12` | días por grupo de alimentos (0–7) |
| Hay menores de 18 | poblacion | `edad`, `parentesco` | 1 si algún integrante (parentesco empieza con 1, 2, 3, 5 o 6) tiene edad < 18 |
| Jefatura femenina | concentradohogar | `sexo_jefe` | 1 si = 2 (mujer) |
| Región sur | hogares | `entidad` | 1 si "07" (Chiapas), "12" (Guerrero) o "20" (Oaxaca) |
| Ingreso per cápita | concentradohogar | `ing_cor`, `tot_integ` | ln(`ing_cor` / `tot_integ`); pesos trimestrales de 2024 por persona |
| Tamaño del hogar | concentradohogar | `tot_integ` | personas |
| Edad de quien encabeza | concentradohogar | `edad_jefe` | años |
| Escolaridad de quien encabeza | concentradohogar | `educa_jefe` (01–11) | 4 dummies explícitas; **base: 01–03** (sin instrucción, preescolar, primaria incompleta) |
| Localidad rural | concentradohogar | `tam_loc` | 1 si = 4 (menos de 2,500 habitantes) |
| Hay adultos de 65+ | concentradohogar | `p65mas` | 1 si > 0 |
| Diseño muestral | hogares / concentradohogar | `upm`, `est_dis`, `factor` | `factor` = hogares que representa cada registro |
| Peso por persona | concentradohogar | `factor` × `tot_integ` | sólo para la verificación contra cifras por persona |

### Tres trampas comprobadas en los datos

1. **`menores` de `concentradohogar` NO sirve:** cuenta integrantes de **11 años o
   menos** (descriptor, var. 17). La escala usa **menores de 18**, así que el indicador
   se construye desde `poblacion`. Usar `menores` mezclaría dos definiciones sin
   ningún error visible.
2. **Regla de pase del cuestionario:** si el hogar no contestó «sí» a ninguna de las
   preguntas 1 a 6, el entrevistador pasa a la 17. Por eso `acc_alim7` a `acc_alim16`
   vienen vacías en muchos hogares. Un vacío ahí es un «no», no un faltante. Se
   documenta y no se eliminan esos hogares.
3. **`factor` aparece en las dos tablas de hogar:** al unirlas, quitarlo de una para no
   tener `factor_x` y `factor_y`.

## 3. Construcción de la variable dependiente

Metodología CONEVAL, 3.ª ed., pp. 118–121. La ENIGH pregunta 16 reactivos, pero la
medición oficial usa 6 (hogares sólo con adultos) o 12 (hogares con menores de 18):

| Hogar | Reactivos | Seguridad (0) | Leve (1) | Moderada (2) | Severa (3) |
|---|:--:|:--:|:--:|:--:|:--:|
| Sólo adultos | 6 | 0 | 1–2 | 3–4 | 5–6 |
| Con menores de 18 | 12 | 0 | 1–3 | 4–7 | 8–12 |

- **Dependiente del modelo ordenado:** `ins_ali` ∈ {0, 1, 2, 3}.
- **Dependiente binaria:** `ic_ali` = 1 si `ins_ali` ≥ 2 (carencia por acceso a la
  alimentación).

**Limitación en el consumo (pp. 122–125), sólo para la verificación:**

```
tot_cpond = 2·max(alim17_1, alim17_2) + 1·alim17_3 + 1·alim17_4
          + 4·max(alim17_5, alim17_6, alim17_7) + 3·alim17_8 + 4·alim17_9
          + 0.5·alim17_10 + 0.5·alim17_11 + 0·alim17_12
lca = 1 si tot_cpond <= 42 (dieta pobre o limítrofe)
```

Carencia oficial por acceso a la alimentación nutritiva y de calidad:
`ic_ali_nc` = 1 si `ic_ali` = 1 o `lca` = 1.

## 4. Modelo

```
y*_i = b1·menores18_i + b2·jefa_i + b3·sur_i + g·ln(ingreso_pc_i) + x_i'd + e_i
y_i  = j  si  mu_(j-1) < y*_i <= mu_j,   j = 0, 1, 2, 3
```

- **Estimador principal:** logit ordenado por máxima verosimilitud
  (`statsmodels.miscmodels.ordinal_model.OrderedModel`, `distr="logit"`), **sin
  constante**: los umbrales la absorben.
- **Contraste obligatorio:** logit binario sobre `ic_ali`. Robustez: probit binario,
  probit ordenado y MPL (sólo para comparar, señalando sus límites).
- **Muestra:** la misma en todos los modelos. Hogares con `ing_cor` = 0 (ln no
  definido) u otros faltantes: se cuentan y se reportan antes de excluirlos.
- **Ponderación:** los porcentajes descriptivos y la verificación usan `factor`. Los
  modelos se estiman sin ponderar; el README lo declara y lo justifica.
- **Errores estándar:** agrupados por `upm`, la unidad primaria de muestreo: los hogares
  de una misma UPM comparten choques no observados. Si `OrderedModel` no acepta
  `cov_type="cluster"`, bootstrap por UPM con semilla fija
  (`np.random.default_rng(SEMILLA)`), declarada en el README.
- **Ingreso:** per cápita simple, sin escalas de equivalencia ni deflactores de la
  medición oficial. Se declara como simplificación.

## 5. Signos esperados (anotados antes de estimar)

| Variable | Signo esperado sobre la severidad | Razón |
|---|:--:|---|
| Hay menores de 18 | + | más personas que alimentar; la escala tiene 6 reactivos más |
| Jefatura femenina | + | menor ingreso laboral y redes de apoyo distintas |
| Región sur | + | mayor pobreza y menor acceso a mercados |
| ln(ingreso per cápita) | − | mayor capacidad de compra |
| Tamaño del hogar | ambiguo | dado el ingreso per cápita, efecto incierto |
| Escolaridad de quien encabeza | − | mejor manejo del gasto y mejores empleos |
| Localidad rural | ambiguo | más pobreza, pero también autoconsumo |
| Hay adultos de 65+ | ambiguo | más dependientes, pero reciben pensión |

**Ojo con «menores»:** los hogares con menores responden 12 reactivos y tienen cortes
distintos. Parte de la diferencia estimada puede venir de la escala misma y no sólo de
la situación del hogar. Se discute en la sección de identificación.

## 6. Qué se reporta

1. Distribución ponderada de `ins_ali`: nacional, por tipo de hogar y en las tres
   entidades del sur frente al resto.
2. Cuadro del logit ordenado: coeficientes, errores agrupados, N, log-verosimilitud y
   umbrales.
3. **AME** (no MEM) de cada variable de interés sobre P(`ins_ali` ≥ 2) y sobre cada
   categoría, en puntos porcentuales, con intervalo al 95 %. Se calculan a mano, como
   en `Clase_07` (`OrderedResults` no tiene `get_margeff()`); los intervalos, por
   método delta o bootstrap [decidir el jueves].
4. Prueba de razón de verosimilitudes para la significancia conjunta de la región.
5. AME del logit y del probit binarios junto a los del ordenado.
6. Revisión informal de líneas paralelas: coeficientes de logits binarios a distintos
   cortes.

## 7. Verificación

1. **Contraste con números publicados** (`datos/referencia_inegi/2_pm_cc_2024.xlsx`,
   hoja «Cuadro 7»): porcentaje de **personas** (peso `factor` × `tot_integ`) en
   seguridad, inseguridad leve, moderada y severa, y con limitación en el consumo, en
   2024, nacional y en Chiapas, Guerrero y Oaxaca. También la carencia nacional
   `ic_ali_nc` contra `10_pm_ip_2024.xlsx`. Se reporta cada diferencia en puntos
   porcentuales.
2. **Dos implementaciones:** log-verosimilitud del logit ordenado programada a mano y
   maximizada con `scipy.optimize` (BFGS más iteraciones de Newton), contra
   `OrderedModel` llevado al máximo con Newton. Tolerancias: 1e-6 en coeficientes y
   umbrales, 1e-3 relativa en errores estándar. *Actualizado el 18 de diciembre: la
   tolerancia original era 1e-4; al implementarla se vio que el BFGS de `statsmodels`
   con su tolerancia por omisión se detiene antes del máximo (a 1.7 % de un error
   estándar), así que la comparación se hace contra el máximo exacto y esa distancia se
   reporta aparte.*
3. **Identidades:** las probabilidades predichas de cada hogar suman 1 y están en
   (0, 1); los AME de cada variable suman 0 entre las cuatro categorías.

## 8. Qué NO hay que hacer

- No usar `menores` de `concentradohogar` como «hay menores de 18».
- No tratar los vacíos de `acc_alim7`–`acc_alim16` como faltantes.
- No eliminar faltantes en silencio (`statsmodels` lo hace sin avisar: BUG 02).
- No codificar categóricas con `pd.factorize`, `cat.codes` ni `LabelEncoder` (BUG 03).
- No incluir todas las categorías de una dummy junto con los umbrales (BUG 01):
  revisar el número de condición.
- No interpretar coeficientes del logit como efectos marginales.
- No usar lenguaje causal.
- No reportar ninguna cifra que no salga de un archivo en `resultados/`.
