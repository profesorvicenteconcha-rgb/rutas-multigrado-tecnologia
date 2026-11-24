# Reglas de redacción y conexión con IA para las rutas multigrado

**Documento de referencia para autores y revisores**
**I.E. Escuela Normal Superior Miguel de Cervantes Saavedra**
**Área de Tecnología e Informática — Guacarí, Valle del Cauca**

**Última actualización:** noviembre de 2026
**Reemplaza a:** `reglas_redaccion.md` (octubre de 2026) y al `brief_de_continuidad_2027.md` (en lo relativo a reglas).

---

## Principio fundamental

**Cada página debe sostenerse por sí sola.**

Un estudiante que llegue directamente a cualquier grado de cualquier ruta —sin haber leído las otras páginas— debe poder entender el contenido completo sin sentirse perdido ni con la sensación de "haber llegado tarde".

Este principio rige todas las reglas que siguen.

---

# PARTE 1 — Reglas de redacción general

## Regla 1 — No hacer referencias cruzadas entre rutas ni entre grados

**Prohibido:**

- "En la ruta anterior…"
- "En las rutas anteriores…"
- "Como vimos en la Lección N…"
- "En la Lección N aprendiste…"
- "Ya lo viste en…"
- "Ya conoces…" (cuando presupone contenido externo a la página)
- "En el grado N descubriste…"
- "En la mirada anterior vimos…"

**Alternativa válida:** presentar el concepto como algo nuevo, describiéndolo con independencia.

| Prohibido | Correcto |
| :--- | :--- |
| "Algunos ya los conoces de rutas anteriores" | "Vale la pena conocerlos desde el principio" |
| "Resistencia: el componente que frena la corriente. Ya lo viste en las rutas 1 y 2." | "Resistencia: el componente que frena la corriente, hecho de carbón y cubierto de bandas de colores. Es el protagonista de esta ruta." |
| "En la mirada anterior vimos que la resistencia es un freno" | "La resistencia es el freno que se opone al paso de la corriente" |

**Excepción:** las referencias internas a secciones de la misma lección sí están permitidas (ver Regla 9 y regla 3.14).

---

## Regla 2 — No prometer contenido futuro

**Prohibido:**

- "Más adelante veremos…"
- "En la próxima lección…"
- "En la próxima mirada…"
- "Lo veremos con detalle en…"
- "En una lección posterior aprenderás…"
- "Próximamente…"
- "En la Lección 6: Laboratorio Integrador…"
- "En el Taller Final (Semana 11)…"

**Alternativa válida:** cerrar la idea en la misma frase, sin derivar a contenido futuro.

| Prohibido | Correcto |
| :--- | :--- |
| "En la próxima mirada (Grado 8°) podrás calcularla con exactitud." | "Esa relación es tan perfecta que Georg Ohm la describió con una fórmula matemática. La ley de Ohm es una de las herramientas más importantes de toda la electrónica." |
| "Más adelante exploraremos cómo se usa este principio." | "Ese principio es el que obliga a los ingenieros a calcular la potencia que cada componente puede soportar antes de conectarlo." |
| "En una lección posterior aprenderás a leer ese código secreto." | "En este curso aprenderás a leer esas rayitas cuando llegue el momento." |

**Excepción válida:** cuando la referencia apunta a contenido dentro del mismo portal (por ejemplo, "Explora las otras miradas del mismo fenómeno" con enlaces reales a las páginas disponibles).

**Nota sobre los puentes hacia la PCB:** los puentes de las lecciones del P2 pueden señalar la contribución de la lección al proyecto final **sin nombrar el taller, la lección o la semana**. La fórmula permitida es describir la aplicación, no la lección donde se verá. Ver regla 3.15 y 3.28.

---

## Regla 3 — Evitar el lenguaje de "progreso" cuando el estudiante no ha vivido el "antes"

**Prohibido (o usar con cuidado):**

- "Antes las computadoras eran grandes y pesadas."
- "Los LEDs reemplazaron a las bombillas incandescentes."
- "Los monitores de tubo ocupaban mucho espacio."

**Alternativa válida:** partir del presente que el estudiante conoce y desde ahí descubrir el pasado.

| Enfoque de progreso | Enfoque de descubrimiento |
| :--- | :--- |
| "Los LEDs reemplazaron a las bombillas" | "¿Por qué la linterna de tu celular gasta menos batería que una linterna vieja?" |
| "Las pantallas antes eran de tubo" | "¿Por qué la pantalla de tu celular se ve mejor que la de un televisor antiguo?" |
| "Las computadoras antes eran grandes" | "¿Cómo cabe toda la música que escuchas en un aparato del tamaño de tu mano?" |

---

## Regla 4 — No usar galicismos, anglicismos innecesarios ni términos de otras lenguas

**Prohibido:**

- "Medaille" → usar "Medalla"
- "Datasheet" (en texto principal) → usar "hoja de datos" (aunque se puede mencionar "datasheet" como término técnico entre paréntesis en su primera aparición)
- "Feedback" → usar "retroalimentación"
- "Input/output" → usar "entrada/salida"
- "Bug" → usar "error" o "fallo"

**Excepción válida:** términos técnicos de uso universal que no tienen traducción consolidada (LED, USB, Wi-Fi, HTML, TTL, PCB, SMD, MOSFET, BJT, TPU).

**Regla complementaria (3.22):** el término principal de cualquier concepto técnico debe ir siempre en español. Si se considera necesario incluir el término en inglés, este debe ir entre paréntesis después del español, y solo en la primera aparición en la lección.

- **Correcto:** "hoja de datos (en inglés, datasheet)", "barandillas de seguridad (en inglés, guardrails)", "conjunto de datos (en inglés, dataset)".
- **Incorrecto:** "datasheet (hoja de datos)", "Guardrails (barandillas de seguridad)", "Dataset (conjunto de datos)".

---

## Regla 5 — Unificar el vocabulario colombiano

Preferir términos colombianos sobre términos formales o de otros países:

| Término formal | Término preferido en Colombia |
| :--- | :--- |
| Válvula de retención | Válvula cheque |
| Cinta de enmascarar | Cinta de enmascarar (o cinta de papel, cinta beige) |
| Cinta aislante | Cinta aislante (o cinta negra) |
| Portapilas | Portapilas |
| Multímetro | Multímetro |

**Aclaración:** cuando un término tiene varias variantes en Colombia, mencionarlas todas la primera vez: "válvula cheque (también conocida como antirretorno o de retención)".

---

## Regla 6 — Los símbolos deben ser consistentes con la convención del curso

Usamos exclusivamente el estilo europeo (IEC/ISO):

- **Resistencia:** rectángulo (no zigzag).
- **Pila:** dos líneas paralelas (una larga, una corta).
- **Tierra:** tres líneas decrecientes.
- **LED:** triángulo + barra + flechas hacia afuera.

**Excepciones:**
1. En la tabla "vocabulario visual de ingeniería" del grado 10 (ruta 3) se muestran ambos estilos (IEC y ANSI), porque es el cierre de la trilogía y conviene que el estudiante reconozca ambos.
2. En el grado 9° (Mirada Sistémica) se muestran ambos estilos (IEC y ANSI), porque la mirada sistémica integra hardware y software, y en la práctica el estudiante se encontrará con ambas convenciones. La familiaridad con ambos estilos es parte de la competencia tecnológica.
---

## Regla 7 — Revisar los textos de las infografías por errores lexicográficos y matemáticos

Antes de publicar una infografía, revisar:

- ☐ Errores tipográficos (letras faltantes o sobrantes).
- ☐ Errores gramaticales (concordancia, preposiciones, artículos).
- ☐ Errores de variables (fórmulas con letra equivocada).
- ☐ Errores de operadores (× en lugar de −, · en lugar de /).
- ☐ Galicismos o anglicismos innecesarios.
- ☐ Todos los símbolos de resistencia en estilo europeo.
- ☐ Todos los textos en español.
- ☐ Sin marcas de agua ni firmas.

---

## Regla 8 — Las actividades familiares no se "certifican"

**Prohibido:**

- Firmas de padres o cuidadores.
- "Confirmo que trabajamos juntos."
- "Nombre del adulto responsable."
- Cualquier mecanismo de verificación o control.

**Correcto:**

- Nota narrativa escrita por el estudiante.
- Preguntas abiertas de reflexión ("¿Con quién trabajé?", "¿Qué me sorprendió?").
- Espacio para la voz del estudiante, no para la validación del adulto.

### 8.1. Fundamento de esta regla

Esta decisión no es una omisión, sino una postura pedagógica intencional que se sostiene en cinco referentes convergentes:

| Referente | Aporte |
| :--- | :--- |
| Vygotsky (ZDP) | La familia como mediadora cultural que ayuda a interiorizar el concepto. |
| Deci y Ryan (Autodeterminación) | La verificación externa reduce la motivación intrínseca incluso cuando aumenta el cumplimiento a corto plazo. |
| Bruner / Wood, Bruner y Ross (Andamiaje) | El apoyo temporal del adulto sostiene el aprendizaje mientras el estudiante gana autonomía. |
| Feuerstein (Mediación) | El aprendizaje mediado es distinto del aprendizaje directo; la familia cumple una función irremplazable. |
| Epstein et al. (2019) | La corresponsabilidad familia-escuela se construye sobre la confianza y el diálogo, no sobre el control. |

### 8.2. Lo que se adopta en su lugar

| Práctica que se evita | Práctica que se adopta |
| :--- | :--- |
| Exigir firma de los padres. | Invitar al estudiante a conversar con quien quiera. |
| Calificar "si escuchó el podcast". | Valorar lo que el estudiante pensó sobre el contenido. |
| Pedir "evidencia" del trabajo en casa. | Registrar la reflexión personal en la bitácora. |
| Convertir el audio-guía en tarea. | Ofrecerlo como material de repaso y conversación. |

### 8.3. Instrumento de evaluación

La voz del estudiante es la evidencia. Los instrumentos son:

1. Bitácora del estudiante con preguntas abiertas: "¿Con quién hablé sobre lo que aprendí?", "¿Qué me sorprendió más?", "¿Qué le contaría a un amigo sobre esto?".
2. Nota narrativa personal al final de cada taller.
3. Participación espontánea en clase cuando comparte lo conversado en casa.

---

## Regla 9 — Las referencias internas al portal son válidas

Las referencias a las otras miradas de la misma ruta son válidas, siempre que:

1. Apunten a páginas que ya existen.
2. Usen el nombre del arquetipo ("la mirada estructural") y no un número ("la próxima mirada").
3. Se presenten como opciones ("si te da curiosidad, explora…") y no como obligaciones.

**Complemento (3.14):** también se permite la referencia interna a secciones de la misma lección, con la fórmula *"Como viste en esta misma lección…"*.

- **Fórmula permitida:** "Como viste en esta misma lección…"
- **Fórmula prohibida:** "Como viste en la lección anterior…", "Recuerda que en L1…", "El puente que ya conoces…"

---

## Regla 10 — Fomentar la búsqueda autónoma de ayuda

Esta regla complementa la anterior y establece la postura del proyecto frente a las estrategias de nivelación y refuerzo.

**Prohibido:**

- Asignar jornadas de refuerzo obligatorias sin consultar al estudiante.
- Tratar la búsqueda de ayuda como señal de debilidad o fracaso.
- Convertir la nivelación en una sanción.

**Correcto:**

- Jornadas de nivelación y refuerzo activadas a petición del estudiante o de sus cuidadores.
- Reconocer la búsqueda de ayuda como una estrategia de aprendizaje autorregulado (Schunk & DiBenedetto, 2020).
- Promover la corresponsabilidad familia-escuela (Epstein et al., 2019) sin delegar la decisión al adulto.

**Fundamento:** la teoría social cognitiva (Schunk & DiBenedetto, 2020; Karabenick & Newman, 2006) sostiene que la búsqueda de ayuda es una de las estrategias metacognitivas más avanzadas: el estudiante monitorea su comprensión, reconoce sus dificultades y toma la iniciativa de solicitar apoyo. El diseño del proyecto no solo permite sino que fomenta esa iniciativa, en coherencia con la postura general del proyecto sobre la autonomía del estudiante.

---

## Regla 11 — Nota de seguridad después de la lista de materiales

**Esta regla es nueva (noviembre de 2026).**

Cuando una actividad implique **cortar, pelar cables, soldar, generar gases o manipular sustancias**, se debe insertar una nota de seguridad **después de la lista de materiales y antes del procedimiento**. La nota debe mencionar:

- Los elementos de protección personal (EPP) necesarios: gafas, guantes, delantal.
- La ventilación si hay gases (soldadura, flux, vapores).
- La supervisión del docente si aplica.
- El protocolo de emergencia (quemaduras, salpicaduras, cortocircuitos).

**Formato HTML obligatorio:**

```html
<div class="nota-seguridad">
  <p><strong>⚠️ Seguridad — Elementos de protección personal:</strong> [descripción específica].</p>
</div>
```

**Clase CSS obligatoria** (debe existir en `styles.css`):

```css
.nota-seguridad {
  background: #ffebee;
  border-left: 5px solid #dc2626;
  padding: 1rem 1.1rem;
  border-radius: 0 var(--radius-btn) var(--radius-btn) 0;
  margin: 1rem 0;
}
.nota-seguridad p {
  margin: 0;
  color: #7f1d1d;
  font-size: 0.96rem;
}
```

**Dónde aplica:**

| Lección | ¿Aplica? | Motivo |
| :--- | :---: | :--- |
| L1 P2 (6°) | Opcional | Cortes de cartón (si el docente no lo entrega pre-cortado). |
| L1 P2 (7°) | Sí | Manipulación de cables caimán. |
| L1 P2 (8°) | Sí | Manipulación de cables y componentes. |
| L1 P2 (10°) | No | Análisis escrito. |
| L2 P2 (6°) | Sí | Cortes de cables para ajustar tamaño. |
| L2 P2 (7°) | Sí | Cortes de cables. |
| L2 P2 (8°) | Sí | Cortes de cables y uso de multímetro. |
| L2 P2 (10°) | No | Análisis escrito. |
| L6 P2 (8° y 10°) | Obligatoria | Soldadura, estaño, flux, vapores. |
| L6 P2 (6° y 7°) | No | Diseño digital, sin materiales físicos. |

### Regla 12 — Cero minuteo en planes de aula y materiales HTML

Esta directriz metodológica y legal se incorpora formalmente al Plan de Área (noviembre de 2026):

* **Prohibición absoluta:** Los planes de aula, guías de aprendizaje y materiales HTML **no asignan minutos** a las actividades (ejemplos prohibidos: *"10 min de apertura, 30 min de desarrollo"* o *"en los primeros 5 minutos"*). El minuteo rígido crea falsas expectativas de cumplimiento normativo, resta flexibilidad pedagógica al docente y expone el plan de área a interpretaciones punitivas o auditorías excesivamente formalistas.
* **Modelo alternativo:** En su lugar, el Plan de Aula indica claramente qué se ejecuta en cada bloque temporal amplio según la semana de trabajo:
  * *Ejemplo correcto:* **SEMANA 1:** Activación de saberes previos, lectura de la cápsula y planteamiento del taller.
  * *Ejemplo correcto:* **SEMANA 2:** Continuación del taller práctico, pruebas de funcionamiento y cierre metacognitivo.
* **Alineación horaria:** Esta distribución por semanas respeta de forma estricta la intensidad horaria institucional (2 horas semanales para los grados 6° a 9°; 1 hora semanal para los grados 10° y 11°), sin comprometer metrajes de tiempo exactos por minuto.
* **Fundamento jurídico y pedagógico:** Esta disposición se ampara en la **autonomía escolar** consagrada en el artículo 77 de la Ley 115 de 1994 y en la **libertad de cátedra** establecida en el artículo 27 de la Constitución Política de Colombia, protegiendo la potestad del docente para gestionar los tiempos de aprendizaje según el ritmo de sus estudiantes. Ninguna norma del ordenamiento jurídico colombiano exige minuteo en la planeación curricular.

## Regla 13 — Accesibilidad del HTML

Todos los HTML deben ser accesibles para lectores de pantalla y para personas con discapacidades visuales, auditivas o cognitivas. La accesibilidad no es un añadido: es parte del diseño.

**Elementos obligatorios:**

| Elemento | Cómo se aplica |
| :--- | :--- |
| **HTML semántico** | Uso de `<header>`, `<nav>`, `<main>`, `<section>`, `<article>` y `<footer>` en lugar de `<div>` genéricos. El contenido principal siempre debe ir dentro de `<main id="contenido-principal">`. |
| **Idioma** | La etiqueta `<html>` debe incluir `lang="es"`. |
| **Jerarquía de encabezados** | Un solo `<h1>` por página, seguido de `<h2>`, `<h3>`, etc., sin saltarse niveles. |
| **Texto alternativo (`alt`)** | Todas las imágenes deben tener un atributo `alt` descriptivo. Si la imagen es puramente decorativa, usar `alt=""`. |
| **Botones con emoji** | Los botones que solo tienen un emoji (como el de pausa o descarga) deben incluir `aria-label` para que el lector de pantalla sepa qué hacen. |
| **Foco visible** | El CSS debe mostrar claramente el contorno de foco (`:focus-visible`) para quienes navegan con el teclado. |
| **Contraste WCAG AA** | El texto normal debe tener un contraste mínimo de 4.5:1 con el fondo. |
| **No depender del color** | La información no debe transmitirse únicamente por el color (ej. si algo es un error, no basta con que sea rojo; debe tener un ícono o texto). |
| **Skip link** | Un enlace oculto "Saltar al contenido" al inicio del `<body>` que permita a los usuarios de teclado evitar el menú de navegación. |
| **Guía PDF (Transcripción)** | La Guía PDF (`pdf/grado[#].pdf`) actúa como la transcripción de la lección y debe estar disponible para descarga en el `top-nav-bar` y en el bloque del podcast. |
| **Descarga de audio** | El bloque del podcast debe incluir un enlace para descargar el archivo MP3. |
| **Contenido denso** | La información histórica o técnica muy extensa debe presentarse en bloques desplegables (`<details>`) para mantener el ritmo de lectura. |

## Regla 14 — Lectura por Voz (TTS) con control de reproducción

Todos los HTML deben incluir un sistema de lectura por voz (Text-to-Speech) que permita al estudiante escuchar el contenido del `<main>`. Este sistema debe ofrecer control total sobre la reproducción:

### Requisitos técnicos:
- El código debe estar centralizado en el archivo externo `js/lector.js`.
- La interfaz debe contar con dos botones en el `top-nav-bar`:
  1. **Botón Play/Pausa** (`id="btn-leer"`): Cambia dinámicamente entre `"🔊 Escuchar"`, `"⏸️ Pausar"` y `"▶️ Continuar"`.
  2. **Botón Detener** (`id="btn-detener"`): Aparece solo durante la reproducción o pausa, y cancela la lectura por completo.
- El script debe ignorar emojis y símbolos para evitar lecturas extrañas.
- Si el navegador no soporta la API de voz (`SpeechSynthesis`), ambos botones deben ocultarse automáticamente.

> **Fundamento pedagógico:** Esta función responde a los principios del Diseño Universal para el Aprendizaje (DUA/CAST, 2018). La posibilidad de pausar y reanudar reduce la carga cognitiva (Sweller, 1988) al permitir que el estudiante procese la información a su propio ritmo, tome notas o descanse, sin perder el hilo de la lección.

---

# PARTE 2 — Reglas de conexión con IA

Estas reglas rigen los bloques formales de conexión con la Inteligencia Artificial que se insertan en cada lección del Primer y Segundo Periodo.

## 3.1. Autonomía

Ninguna lección hace referencia a lecciones anteriores. Un estudiante nuevo en la institución debe poder entenderla.

No se usan frases como *"como viste en..."*, *"el puente que ya conoces"*, *"recuerda que..."*.

**Excepción:** las referencias internas a la misma lección sí están permitidas (ver 3.14).

---

## 3.2. Español

- **"Hoja de datos"** en lugar de *datasheet*. La primera aparición puede incluir `(en inglés, datasheet)`; las siguientes, solo "hoja de datos".
- Otros términos técnicos se traducen o se explican la primera vez: *"procesador gráfico (GPU)"*, *"núcleos"*, *"píxeles"*, *"modelo RGB"*.

---

## 3.3. Patrón de inserción

- **Puente breve** en el cuerpo de la lección (donde hay contenido ancla), de 1–2 oraciones. Dice la idea, no promete nada.
- **Bloque formal** al final, entre el podcast y el cierre metacognitivo. Es el último bloque de contenido.

**Excepción (3.28):** en 6°, 7° y 8° no se usan puentes. Solo bloque formal.

---

## 3.4. Estructura del bloque formal

```html
<div class="highlight-box" style="border-left-color: var(--c-gX); background: #...;">
  <p>
    <strong>🧠 Conexión con la IA: [título específico].</strong>
    [Párrafo explicativo: 2–5 oraciones. Introduce el concepto desde cero,
    lo ancla en el contenido de la lección, lo conecta con la IA.]
  </p>
  <p style="margin-top: 0.6rem;">
    <strong>Pregunta:</strong> [pregunta del tipo asignado.]
  </p>
</div>
<!-- Advertencia para el docente: [simplificación que se evita]. -->
```

---

## 3.5. Tipo de pregunta por grado

| Grado | Mirada | Tipo de pregunta |
| :---: | :--- | :--- |
| **6°** | Curiosa | Predicción |
| **7°** | Comparativa | Comparación |
| **8°** | Estructural | Causa |
| **9°** | Sistémica | Integración |
| **10°** | Analítica | Compromiso |
| **11°** | Experta | Síntesis |

**Definiciones:**

- **Predicción:** "¿qué crees que pasará si…?"
- **Comparación:** "¿en qué se parece X a Y? ¿En qué no?"
- **Causa:** "¿por qué ocurre X?"
- **Integración:** "¿cómo se articula X con Y en un mismo sistema?"
- **Compromiso:** "¿qué tensión hay entre X y Y? ¿Qué se gana y qué se pierde?"
- **Síntesis:** "¿por qué se cumple X en todos los casos?"

---

## 3.6. Términos definidos

Cada bloque define sus términos la primera vez que aparecen (*LED, válvula cheque, carga, pesos, TDP, transistor, optoelectrónica, patrón, acuerdo, diversidad, etiqueta, insumo, núcleos, Amdahl, paralelismo, capacitancia parásita, riel partido, contacto, reposo, decisión, conexión oculta, cuello de botella*).

---

## 3.7. Advertencia contra simplificación

Cada bloque incluye un comentario `<!-- Advertencia para el docente -->` que indica la simplificación que se evita.

**Ejemplo:**

```html
<!-- Advertencia para el docente: no decir "la IA piensa como un
     interruptor". Decir "la IA reduce sus operaciones a decisiones
     binarias". -->
```

---

## 3.8. MathJax

Verificar el `<head>` de cada lección antes de usar LaTeX.

- **Lecciones que sí cargan MathJax en P1:** L1 10°, L2 10°, L4 8°, L5 8°, L5 10°.
- **Lecciones que sí cargan MathJax en P2:** L2 10°.
- **En lecciones sin MathJax:** usar texto plano con `<sup>` y `<sub>`.

---

## 3.9. No adelantar contenidos de lecciones posteriores del mismo periodo

Cada conexión con IA se ancla **solo en el contenido que la lección actual ya enseñó**. No se mencionan conceptos que aparecerán en lecciones posteriores del mismo periodo.

- **Caso que lo originó:** En 8° L1 P2, una propuesta mencionaba *"compuertas lógicas"*, que son el contenido central de L4 P2. El estudiante de L1 P2 no las ha visto.
- **Regla práctica:** antes de mencionar un concepto técnico, verificar que aparezca en la lección actual. Si no aparece, reformular sin él.

**Casos adicionales identificados en L2 P2:**

- 7° L2 P2: no usar *"neurona artificial"* ni *"umbral"* (contenido de L3 7°).
- 8° L2 P2: no usar *"entrenamiento"* ni *"datos nuevos"* (contenido de L4 8°).

---

## 3.10. No repetir lo que ya dice una card del cuerpo

Si la lección ya tiene una card o sección que introduce la IA, el bloque formal **la sintetiza en una frase y añade la pregunta de cierre**. No la repite.

- **Caso que lo originó:** En 10° L1 P2, una propuesta repetía lo que ya decía la Card 5 (*"cada operación se reduce a encender y apagar transistores"*). El bloque formal debe aportar la síntesis y la pregunta, no repetir el contenido.
- **Regla práctica:** si la lección ya tiene una sección de IA, el bloque formal empieza con una frase de síntesis (*"Como viste en esta misma lección..."*) y desarrolla solo lo que falta: la pregunta de cierre y el compromiso.

---

## 3.11. No introducir conceptos que la lección no sostiene

Cada afirmación del bloque debe poder rastrearse a una frase de la lección. Si no está, se elimina o se reformula.

- **Caso que lo originó:** En 10° L1 P2, una propuesta decía *"más transistores significan más calor, y el calor limita la velocidad"*, cuando la lección explica lo contrario: que el MOSFET gasta poco y **esa es la razón** por la que se pueden meter miles de millones. También introducía *"refrigeración industrial"*, que no está en la lección.
- **Regla práctica:** antes de escribir una afirmación técnica, buscar la frase de la lección que la respalda. Si no existe, no se escribe.

---

## 3.12. Separar las preguntas del cierre en dos bloques

El cierre metacognitivo tiene dos bloques separados:

- **"Sobre lo que aprendiste":** preguntas de contenido, para evaluar.
- **"Sobre tu proceso":** preguntas metacognitivas alineadas con los campos 1–3 de la sección 1.7.6 (*qué descubrí, qué me costó más, para qué me sirve*).

**Plantilla HTML:**

```html
<section class="cierre-metacognitivo">
  <h3>🧠 Cierre: [título]</h3>
  <p><strong>Sobre lo que aprendiste:</strong></p>
  <ul>
    <li>[pregunta de contenido 1]</li>
    <li>[pregunta de contenido 2]</li>
    <li>[pregunta de contenido 3]</li>
  </ul>
  <p style="margin-top: 1rem;"><strong>Sobre tu proceso:</strong></p>
  <ul>
    <li>¿Qué descubriste hoy que no sabías antes?</li>
    <li>¿Qué fue lo que más te costó entender o hacer?</li>
    <li>¿Para qué te sirve lo que aprendiste hoy fuera del salón?</li>
  </ul>
</section>
```

---

## 3.13. No incluir preguntas sobre la infografía, el podcast u otros materiales en el cierre

El cierre no pregunta por el material de repaso. Si se quiere evaluar la satisfacción con el material, va en una encuesta aparte, no en el cierre.

- **Caso que lo originó:** La pregunta *"¿Qué parte de la infografía te resultó más útil como repaso?"* no es metacognitiva y no se puede responder si la infografía no está publicada (como ocurre en varias lecciones del P2, que dicen *"infografía en preparación"*).
- **Regla práctica:** si la infografía no está publicada, la pregunta no se incluye. Si se quiere conservar la idea, reformularla como pregunta sobre la estrategia de repaso del estudiante, no sobre el material.

---

## 3.14. Referencias internas permitidas

Aunque la regla de autonomía prohíbe referencias a lecciones anteriores, **sí se permite la referencia interna a secciones de la misma lección** cuando es pedagógicamente conveniente.

- **Fórmula permitida:** *"Como viste en esta misma lección..."*
- **Fórmula prohibida:** *"Como viste en la lección anterior..."*, *"Recuerda que en L1..."*, *"El puente que ya conoces..."*

---

## 3.15. No hacer promesas de continuidad

Ningún puente ni bloque anuncia lo que vendrá en lecciones posteriores. Frases como *"al final de la lección veremos por qué"*, *"en la Lección 6: Laboratorio Integrador..."* o *"en el Taller Final (Semana 11)..."* violan la autonomía.

- **Caso que lo originó:** Los cuatro "Puentes hacia la PCB" de L1 P2 y L2 P2 mencionaban *"Lección 6: Laboratorio Integrador"*. Se reformularon como *"De la protoboard a la placa: ..."*, sin mencionar la lección futura.
- **Regla práctica:** el puente dice la idea y nada más. Si se quiere anticipar una aplicación, se describe la aplicación, no la lección donde se verá.

**Fórmula permitida para puentes hacia el proyecto final:**

> *"Esto que aprendiste aquí te sirve para [X], porque cuando diseñes una placa de fabricación real vas a necesitar [Y]."*

Se describe la aplicación, no la lección.

---

## 3.16. El "Kit de IA" por periodo

Cada periodo inicia con un bloque llamado **"Las 3 ideas de la IA que verás en este periodo"** (ubicado en el `index.html` del portal del periodo, justo después del `panel-bienvenida`).

**Naturaleza:** no es contenido evaluable, no tiene nota, no se pregunta en el cierre. Es un "gancho" o marco conceptual mínimo para que el estudiante entienda los términos de IA que se usarán en las conexiones de ese periodo.

**Contenido:** máximo 3 ideas generales (adaptadas al periodo) y una definición sencilla de red neuronal y peso en el P1.

**Regla de autonomía temporal:** el Kit de IA **no debe mencionar números de lección** ni prometer un recorrido lineal (no decir "En la Lección 1 hablaremos de..."). Debe presentar las ideas de forma atemporal para que funcione incluso si el estudiante llega directamente a una lección intermedia.

**Nota pendiente:** definir si el `index.html` es por periodo o por lección. Actualmente la estructura es un `index.html` por lección. Ver sección "Decisiones estructurales pendientes" al final.

---

## 3.17. Regla sobre analogías prematuras

El Kit de IA y las conexiones con IA dentro de las lecciones **solo pueden usar analogías con elementos que el estudiante ya haya visto o que sean de conocimiento cotidiano**.

- **Prohibido:** usar términos técnicos que se introducirán en lecciones posteriores del mismo periodo (ejemplo: no usar "resistencia" en el Kit del P1, porque la resistencia se ve en la L2 de ese periodo; no usar "protoboard" en el P1, porque es del P2; no usar "placa de pruebas" en el portal de L1 P2, porque es contenido de L2 P2).
- **Permitido:** usar analogías cotidianas (llave de paso, agua, interruptor, control de volumen) o términos ya vistos en la lección actual.

---

## 3.18. Coherencia con el contexto y el presupuesto

No usar calificativos económicos que contradigan el plan de área. Si el plan define un componente como de "bajo costo" (ej. chips 74xx), la lección no debe llamarlo "costoso". La redacción debe alinearse con la realidad de la institución.

---

## 3.19. Integridad de las secciones

No interrumpir la explicación de un concepto insertando otro en medio. Si se necesita añadir una advertencia de seguridad (ej. el diodo guardián, la estática ESD) o un componente nuevo, crear un bloque separado (nueva Card o recuadro al final de la sección).

---

## 3.20. Trazabilidad de la evaluación

Todo concepto teórico, de seguridad o de cálculo introducido en el cuerpo de la lección debe tener al menos una pregunta correspondiente en el bloque "Sobre lo que aprendiste" del cierre metacognitivo. No se puede evaluar lo que no se explicó.

---

## 3.21. Precisión en las referencias visuales

Evitar el uso de coordenadas espaciales ("esquina superior izquierda") para referirse a una imagen. Usar fórmulas como "si observas las imágenes de abajo..." o "en el esquema verás...", que no obligan al estudiante a devolverse o a buscar un detalle específico.

---

## 3.22. Política de traducción de términos técnicos

(Ver Regla 4, complemento.)

---

## 3.23. Coherencia con la tenencia real de recursos

No asumir que la institución posee un inventario de hardware si no está confirmado. Si un recurso (como las tarjetas micro:bit) es de propiedad personal de los docentes y no un activo fijo, el documento debe declararlo explícitamente. Las estrategias pedagógicas deben diseñarse para ser resilientes: el uso de simuladores (como MakeCode) debe ser el plan principal, y el hardware físico, un complemento rotativo.

**En el caso específico de las micro:bits:** las 5 tarjetas son de propiedad personal de los docentes. El diseño de las lecciones del P3 debe priorizar el simulador de MakeCode y usar el hardware físico solo para pruebas rotativas por grupo.

---

## 3.24. Regla del Prototipado Híbrido (Metodología oficial)

El área adopta el Prototipado Híbrido como estándar para los periodos 2 y 3. Todo taller debe dividirse en:

- **Fase Digital:** Uso de simuladores (EasyEDA, MakeCode, Tinkercad).
- **Fase Física:** Materialización inmediata en Placas Perforadas (Perfboard) en el P2, o rotación de hardware físico (micro:bits) en el P3.

**Queda prohibido** diseñar talleres que dependan exclusivamente de la fabricación externa (fábricas de PCB) o de la disponibilidad total de hardware.

---

## 3.25. Regla de Seguridad Integral (SG-SST)

Todos los talleres que impliquen cortar, pelar cables o usar electricidad deben incluir un bloque visible de seguridad (gafas, manejo de herramientas y descarga de estática). El protocolo SG-SST es obligatorio en el diseño de las lecciones. Ver Regla 11 para el formato HTML.

---

## 3.26. Regla de Protección de Hardware

En los montajes físicos, los chips y microcontroladores no se sueldan directamente; se usan zócalos o protoboards. Se debe advertir siempre sobre el riesgo de la electricidad estática (ESD).

---

## 3.27. Regla de Interactividad para Datos Complejos

La información histórica o técnica muy densa debe presentarse en bloques desplegables (`<details>`) para mantener el ritmo de lectura del estudiante, sin sacrificar la profundidad de la mirada estructural y analítica.

---

## 3.28. Regla sobre puentes de IA por grado

**Esta regla es nueva (noviembre de 2026).**

- **6°, 7° y 8°:** no se usan puentes de IA en el cuerpo de la lección. Solo bloque formal al final.
- **10°:** se evalúa caso por caso. Si el puente repite el bloque formal o adelanta contenido, se elimina. Si aporta una idea distinta y anclada, se conserva.
- **9° y 11°:** cuando existan sus lecciones, se decidirá caso por caso, siguiendo la misma lógica de 10°.

**Razón:** en 6°, 7° y 8° los puentes de L1 P2 y L2 P2 repetían el bloque formal o adelantaban contenido de lecciones posteriores. Eliminarlos reduce la redundancia y respeta la progresión vertical.

**Los puentes hacia la PCB (proyecto final) no son puentes de IA.** Se rigen por la regla 3.15 y sí se conservan, reformulados para describir la aplicación sin nombrar la lección futura.

---

# PARTE 3 — Progresión vertical

## 3.1. Progresión vertical por periodo (no por grado)

Cada periodo tiene su propia progresión vertical. Las palabras clave del P1 no se repiten en el P2, y las del P2 no se repiten en el P3.

### Progresión del P1 (cerrada)

| Lección | 6° | 7° | 8° | 10° |
| :--- | :--- | :--- | :--- | :--- |
| **L1** | interruptores | válvula | carga contable | compromiso |
| **L2** | señal | peso | TDP | peso / TDP |
| **L3** | dirección | umbral | transistor | optoelectrónica |
| **L4** | patrón | acuerdo | diversidad | etiqueta / insumo |
| **L5** | caminos | delta / núcleos | Amdahl | paralelismo |

### Progresión del P2 (en construcción)

| Lección | 6° | 7° | 8° | 9° | 10° | 11° |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L1** | decisión | reposo | contacto | sistema | transistor | semisumador |
| **L2** | conexión oculta | cuello de botella | riel partido | continuidad | capacitancia parásita | unicidad |
| **L3** | reserva | filtro | polaridad | — | estabilidad | — |
| **L4** | combinación | condición | tabla de verdad | — | sistema experto | — |
| **L5** | ancla | seguridad | nodo | — | GIGO | — |
| **L6** | automatización | interconexión | precisión | — | cadena de valor | — |

**Nota:** las celdas con "—" están pendientes de definir. Las palabras clave de 9° y 11° en L1 y L2 son propuestas (noviembre de 2026) y deben confirmarse.

**Regla práctica:** antes de proponer una palabra clave para una lección nueva, verificar que no se haya usado en el mismo grado en una lección anterior del mismo periodo ni en el periodo anterior.

---

# PARTE 4 — Fundamentos pedagógicos del proyecto

Esta sección documenta los referentes teóricos que sustentan las decisiones de diseño y redacción del proyecto. Sirve como referencia interna para autores, revisores y docentes nuevos en el área.

| Referente | Aporte | Aplicación en el proyecto |
| :--- | :--- | :--- |
| **Vygotsky (ZDP)** | La familia como mediadora cultural; la conversación familiar como espacio de interiorización conceptual. | La decisión de no certificar el trabajo familiar (Regla 8). |
| **Deci y Ryan (Autodeterminación)** | Las tres necesidades psicológicas básicas: autonomía, competencia y vínculo. Los sistemas de verificación externa reducen la motivación intrínseca. | La libertad del estudiante para elegir con quién conversar y cuándo. |
| **Wood, Bruner y Ross (Andamiaje)** | El apoyo temporal de un adulto o par sostiene el aprendizaje mientras el estudiante gana autonomía. | Los talleres progresivos; la estructura "hago contigo → hago solo → te enseño a otro". |
| **Feuerstein (Mediación)** | Distinción entre aprendizaje directo y aprendizaje mediado. | La familia como mediadora irremplazable, más allá del control formal. |
| **Epstein et al. (2019) (Corresponsabilidad)** | El modelo de esferas de influencia superpuestas sostiene que el desarrollo académico y social del estudiante se potencia cuando familia, escuela y comunidad colaboran. | La familia como corresponsable del proceso, no como auditora de tareas. |
| **Schunk & DiBenedetto (2020); Karabenick & Newman (2006) (Búsqueda de ayuda)** | La búsqueda de ayuda es una estrategia de aprendizaje autorregulado de alto valor: el estudiante monitorea su comprensión y toma la iniciativa de solicitar apoyo. | Las jornadas de nivelación se activan a petición del estudiante o de sus cuidadores (Regla 10). |
| **Kolb (Aprendizaje experiencial)** | Ciclo de cuatro etapas: experiencia concreta → observación reflexiva → conceptualización abstracta → experimentación activa. | Estructura interna de cada lección (analogía → desarrollo → taller → cierre metacognitivo). |

---

# PARTE 5 — Checklist de revisión final

Antes de dar por terminado un archivo HTML, buscar y eliminar:

## 5.1. Referencias prohibidas

- ☐ "En la ruta…" / "En las rutas anteriores…"
- ☐ "En la lección…" / "En la lección anterior…"
- ☐ "En el grado…" / "En el grado anterior…"
- ☐ "Como vimos en…"
- ☐ "Ya conoces…" / "Ya viste…"
- ☐ "Más adelante…" (cuando promete contenido futuro)
- ☐ "Próximamente…"
- ☐ "En la próxima mirada…"
- ☐ "En una lección posterior…"
- ☐ "Lo veremos con detalle…"
- ☐ "Lección 6: Laboratorio Integrador…"
- ☐ "Taller Final (Semana 11)…"

## 5.2. Reglas de actividades familiares

- ☐ ¿Alguna actividad familiar exige firma o certificación? → Eliminar.
- ☐ ¿Alguna jornada de refuerzo se asigna sin consultar al estudiante? → Reemplazar por activación a petición.
- ☐ ¿El lenguaje trata la búsqueda de ayuda como debilidad? → Reformular.
- ☐ ¿Se usa algún mecanismo de verificación del trabajo en casa? → Sustituir por nota narrativa del estudiante.

## 5.3. Reglas de conexión con IA

- ☐ ¿El bloque formal define todos los términos técnicos en su primera aparición?
- ☐ ¿El bloque formal tiene pregunta del tipo asignado al grado?
- ☐ ¿El bloque formal tiene `<!-- Advertencia para el docente -->`?
- ☐ ¿El bloque formal adelanta contenido de lecciones posteriores del mismo periodo?
- ☐ ¿El bloque formal repite lo que ya dice una card del cuerpo?
- ☐ ¿El puente de IA (si existe) repite el bloque formal o adelanta contenido? → Si es 6°, 7° u 8°, eliminar el puente.
- ☐ ¿El puente hacia la PCB (proyecto final) menciona "Lección 6", "Taller Final" o "Semana 11"? → Reformular.

## 5.4. Reglas de seguridad (Regla 11)

- ☐ ¿La actividad implica cortar, pelar cables, soldar, generar gases o manipular sustancias?
- ☐ Si la respuesta es sí: ¿hay un bloque `.nota-seguridad` después de la lista de materiales?
- ☐ ¿La nota menciona EPP, ventilación y supervisión?

## 5.5. Reglas de estructura HTML

- ☐ ¿El HTML está bien formado (sin `</section>` de más ni faltantes)?
- ☐ ¿El bloque formal de IA está cerrado con `</div>`?
- ☐ ¿La navegación tiene 5 botones (sin enlazar al grado actual)?
- ☐ ¿Los enlaces a PDF y audio existen?
- ☐ ¿Las imágenes tienen `alt` descriptivo?
- ☐ ¿MathJax está cargado si se usa LaTeX?

---

# PARTE 6 — Decisiones estructurales pendientes

Las siguientes decisiones no están cerradas y deben tomarse antes de seguir creando lecciones:

1. **¿`index.html` por periodo o por lección?**
   - **Opción A:** un `index.html` por periodo (que liste las 5–6 lecciones) y un `index.html` por lección (portal de la lección). El Kit de IA va en el del periodo.
   - **Opción B:** mantener un `index.html` por lección y poner el Kit de IA en el primer `index.html` de cada periodo (L1). Menos elegante.

2. **Navegación de la última lección del periodo (L6 P2).**
   - **Opción A:** 5 botones + un botón destacado "🏁 Cerrar el periodo".
   - **Opción B:** solo "🏠 Portal principal" y "🏁 Cerrar el periodo".

3. **Portal principal a 6 miradas.** Cambiar "Cuatro Miradas" por "Seis Miradas" y añadir las tarjetas de 9° y 11°.

4. **Palabras clave de 9° y 11° en L2 P2.** Confirmar **continuidad** (9°) y **unicidad** (11°).

---

# PARTE 7 — Documento vivo

Este documento es un documento vivo: si en una ruta futura aparece un patrón nuevo que convenga prohibir o preferir —sea de redacción, sea de diseño pedagógico—, se añade a la lista correspondiente.

**Última actualización:** noviembre de 2026.
**Responsable:** Prof. José Vicente Concha Escobar.
**Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra, Guacarí (Valle del Cauca).

---

## Resumen de cambios respecto a la versión de octubre de 2026

| Cambio | Regla |
| :--- | :--- |
| **Nueva** | Regla 11 (nota de seguridad) |
| **Nueva** | Regla 3.28 (puentes de IA por grado) |
| **Ampliada** | Regla 2 (excepción para puentes hacia el proyecto final) |
| **Ampliada** | Regla 3.5 (tipos de pregunta de 9° y 11°) |
| **Ampliada** | Regla 3.15 (fórmula permitida para puentes) |
| **Ampliada** | Regla 3.9 (casos de 7° y 8° en L2 P2) |
| **Consolidada** | Regla 3.22 dentro de la Regla 4 |
| **Actualizada** | Progresión del P2 (con 9° y 11° propuestos) |
| **Nueva sección** | Decisiones estructurales pendientes |