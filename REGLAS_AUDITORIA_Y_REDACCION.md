# REGLAS DE AUDITORÍA Y REDACCIÓN PARA LAS RUTAS MULTIGRADO
**Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra
**Área:** Tecnología e Informática
**Docente:** José Vicente Concha Escobar
**Versión:** 3.0 — Noviembre de 2026
**Ámbito:** Lecciones del segundo periodo 2027 (grados 6° a 11°) y posteriores.
**Complementa:** `reglas_redaccion.md` (reglas generales de redacción y estilo).

---

## 0. Propósito y Principios Rectores

Este documento consolida las reglas de auditoría y redacción que garantizan la **sincronización formal** y la **calidad pedagógica** de los tres artefactos de cada lección:
1. El plan de área global (`PLAN_DE_AREA_GLOBAL_2027_v13.md`).
2. El plan de aula por grado (`json_lN_p2/LNP2_gradoN.json`, 16 campos fijos).
3. La implementación web (`periodo2_leccionN/index.html` + `gradoX.html`).

**Principios Rectores:**
*   **Autocontención:** Cada lección es un universo completo. No se asume que el estudiante leyó la lección anterior.
*   **Contextualización:** Los ejemplos deben hablar del entorno real de Guacarí y el Valle del Cauca.
*   **Rigor Técnico:** La física, la electrónica y las normas editoriales deben ser exactas.
*   **Seguridad:** El autocuidado es un principio pedagógico, no una advertencia tardía.
*   **Invitación, no verificación:** La familia es una aliada en la conversación, no un ente certificador.

Las reglas se agrupan por familia (R-JSON, R-HTML, R-NAV, R-CIE, R-FIG, R-AUD, R-FAM, R-SEG, R-CTX, R-FIS, R-DID, R-EDIT) y cada una indica su criterio de verificación.

---

## 1. Reglas sobre los Planes de Aula (JSON) — R-JSON

> **R-JSON-01.** El JSON debe contener exactamente los **16 campos** definidos por el formato `formatoParaDiligenciar.docm`. No se añaden, renombran ni eliminan campos.
>
> **R-JSON-02.** Cada campo debe estar diligenciado. Si un campo no aplica, se escribe explícitamente la razón.
>
> **R-JSON-03.** Los campos `DBAiPlanAula` y `EvidenciaAprendizajeiPlanAula` (para i = 1, 2, 3) deben estar emparejados: cada DBA tiene su evidencia, y cada evidencia es evaluable (verbo observable).
>
> **R-JSON-04.** `MacroCompetenciaPlanAula` debe contener o englobar los tres DBA. `EjeGeneradorPlanAula` y `PreguntaProblematizadoraPlanAula` deben tener hilo lógico entre sí y con la actividad de la lección.
>
> **R-JSON-05.** `ExploracionSaberesPreviosPlanAula` es el campo que absorbe, además de los saberes previos, la **síntesis de las actividades semanales** del taller. Debe declarar explícitamente el número de semanas y desglosar qué se hace en cada una (Semana 1, Semana 2, etc.).
>
> **R-JSON-06.** `RecursosPlanAula` debe citar solo recursos que existan o que estén declarados como pendientes.
>
> **R-JSON-07.** `EvaluacionPlanAula` debe cubrir las tres evidencias y estructurarse en: formativa, acompañamiento familiar, metacognitiva, sumativa, coevaluación y registro ZETI. La mención al acompañamiento familiar debe remitir al Anexo Pedagógico (secciones 2 y 5).

---

## 2. Reglas sobre los HTML — R-HTML

> **R-HTML-01.** Cada HTML de grado debe consumir los 16 campos del JSON correspondiente, con correspondencia 1:1.
>
> **R-HTML-02.** El `<h1>` del HTML debe coincidir con el título de la mirada declarado en el JSON (`GradoPlanAula`) y con el título del grid del `index.html`.
>
> **R-HTML-03.** El HTML debe cargar la hoja `../css/styles.css` y el script `../js/lector.js`. Los botones `#btn-leer` y `#btn-detener` deben existir.
>
> **R-HTML-04.** El HTML debe incluir el `skip-link` de accesibilidad y el enlace de retorno al portal de la lección (`index.html`).
>
> **R-HTML-05 (Limpieza).** No se incluyen **comentarios dirigidos al docente** dentro del HTML. Las orientaciones docentes viven en `ORIENTACIONES_DOCENTE_P2.md`.
>
> **R-HTML-06.** Los recursos citados (imágenes, pdf, audio) deben existir o estar en el patrón de placeholder ("📸 Imagen en preparación"). Los enlaces a pdf/audio pueden apuntar a archivos aún no creados (404 temporal aceptado).
>
> **R-HTML-07 (Autocontención).** Queda prohibido el uso de frases como "Como viste en esta misma lección...", "Recuerda que en la clase anterior..." o "Como aprendiste en el grado pasado...". Si se requiere un concepto, se explica de nuevo brevemente.
>
> **R-HTML-08 (Cierre de tarjeta).** Para evitar la duplicidad del bloque global "Conexión con la IA", **queda prohibido usar títulos como "Puente hacia la IA" o "Conexión con la IA" al final de las tarjetas de contenido**. En su lugar, cada tarjeta debe cerrar con un recuadro `highlight-box` propio que contenga:
> 1. Un **📌 Para concluir** (una síntesis de la idea clave de esa tarjeta).
> 2. Una **❓ Pregunta para tu bitácora** (una pregunta abierta que invite a la reflexión autorregulada).

---

## 3. Reglas de Navegación — R-NAV

> **R-NAV-01.** En las lecciones **L1, L2 y L3** existen **seis miradas reales** (`grado6.html` … `grado11.html`).
>
> **R-NAV-02.** En las lecciones **L4, L5 y L6** existen **cinco miradas reales** (6° a 10°). El grado 11° no tiene HTML en esas lecciones; en su lugar, el `index.html` debe incluir un **enlace de continuidad** a la L3 del grado 11° (`../periodo2_leccion3/grado11.html`), rotulado como cierre del periodo.
>
> **R-NAV-03.** Cada `gradoX.html` debe incluir el bloque `.nav-estaciones` que permite saltar a las otras miradas de la misma lección, **omitiendo el botón del grado actual**.
>
> **R-NAV-04.** El intro de `.nav-estaciones` debe usar la clase `nav-intro nav-intro-gN` (definida en el CSS), no estilos en línea.
>
> **R-NAV-05.** El `index.html` de cada lección enlaza a `../index.html` (portal raíz) y cada `gradoX.html` enlaza a `index.html` (portal de la lección).

---

## 4. Reglas de Cierre de Periodo — R-CIE

> **R-CIE-01.** El cierre del segundo periodo ocurre en la **lección 6** para los grados 6° a 10°, y en la **lección 3** para el grado 11°.
>
> **R-CIE-02.** Solo en la lección de cierre, cada `gradoX.html` incluye la **Línea de tiempo del Segundo Periodo** (repaso de las lecciones vistas por ese grado). En las demás lecciones, la línea de tiempo **no** se incluye.
>
> **R-CIE-03.** La lección de cierre debe conservar la navegación entre miradas (R-NAV-03) además de la línea de tiempo.

---

## 5. Reglas de Figuras — R-FIG

> **R-FIG-01 (secuencia única).** Cada figura lleva un número secuencial dentro de la lección (`Fig. 1`, `Fig. 2`, …), independientemente del grado.
>
> **R-FIG-02 (partes a/b).** Si una imagen contiene dos partes complementarias (a) y (b) que deben verse juntas, **la imagen misma debe rotularlas**.
>
> **R-FIG-03 (renumeración).** Al insertar una figura nueva en medio de la secuencia, se renumeran las posteriores y se actualizan todas las referencias.
>
> **R-FIG-04 (caption canónica).** Cada figura debe tener: `alt` descriptivo, `<figcaption>` con el número al inicio en negrita (`<strong>Fig. N:</strong>`), y enlace de ampliación.
>
> **R-FIG-05 (Generación con IA).** Cuando se use IA para generar imágenes técnicas, el *prompt* debe especificar el estilo (ej. vectorial plano, captura de pantalla EDA), los componentes exactos (ej. dos chips, pistas rojas/azules) y solicitar explícitamente "Sin texto" para evitar que la IA escriba letras incomprensibles. Si la IA no logra la precisión técnica, el pie de foto debe justificar la simplificación pedagógica.

---

## 6. Reglas de Audio — R-AUD

> **R-AUD-01 (número de episodio).** El rótulo del podcast debe decir **"Episodio N"**, donde **N = número de la lección** (L1 → Episodio 1; L6 → Episodio 6).
>
> **R-AUD-02 (consistencia archivo/rótulo).** El nombre del archivo (`audio/gradoN.mp3`) y el rótulo visible ("Episodio N") deben ser consistentes con la lección.
>
> **R-AUD-03 (un episodio por grado).** Todos los grados de una lección comparten el mismo número de episodio (= número de lección).

---

## 7. Reglas de Acompañamiento Familiar — R-FAM

> **R-FAM-01 (tono).** La nota a la familia debe ser una **invitación casual**, no una imposición. No debe pedir firma, ni "evidencia", ni "confirmación". Debe respetar la diversidad de configuraciones familiares.
>
> **R-FAM-02 (taller del index).** El taller compartido del `index.html` debe ser **genérico y de baja barrera de entrada**: pensado para alguien sin experiencia, que provoque la conversación y el pensamiento crítico.
>
> **R-FAM-03 (diversidad de voz).** Cada nota a la familia debe:
> - Abrir con un gancho distinto (pregunta cotidiana, anécdota, escenario).
> - Usar un registro adecuado al grado.
> - Cerrar con una invitación abierta.
> - **No repetir** las fórmulas "Pídale a su hijo/a que le explique…", "No se requiere firma" ni "No hay tarea" de forma idéntica en los seis grados.
> - Evitar la estructura "formato rígido de tres líneas".
>
> **R-FAM-04 (referencia al Anexo).** Las notas y el bloque de acompañamiento familiar en `EvaluacionPlanAula` remiten al Anexo Pedagógico ("El acompañamiento familiar como conversación, no como verificación", secciones 2 y 5).
>
> **R-FAM-05 (Recordatorio en el portal).** El `index.html` de cada lección debe incluir un recordatorio visual (cerca del inicio) que invite explícitamente a las familias a leer el mensaje que encontrarán al final de cada mirada, aclarando que es una conversación y no una tarea.

---

## 8. Reglas de Seguridad (SG-SST) — R-SEG

> **R-SEG-01 (ubicación).** El bloque `.nota-seguridad` debe ubicarse **después de la lista de materiales y antes del procedimiento**. Nunca al final del taller.
>
> **R-SEG-02 (contenido mínimo).** El bloque debe cubrir, según el caso: EPP (gafas, guantes, cabello), prevención de cortocircuitos, protección ESD (chips), y protocolo de emergencia (quemaduras, salpicaduras, humo).
>
> **R-SEG-03 (tono).** Se redacta como **principio de autocuidado**: "aprender a usar la tecnología también implica aprender a protegerse". Claro, breve y accionable.
>
> **R-SEG-04 (trazabilidad).** El bloque remite al **D.3 del Plan de Área** (SG-SST, Decreto 1072 de 2015, Resolución 0312 de 2019).
>
> **R-SEG-05 (Seguridad química).** En talleres que impliquen soldadura (uso de flux y estaño), se debe advertir explícitamente sobre la ventilación, mantener el rostro alejado del humo y no inhalarlo, ya que los vapores del flux son irritantes.

---

## 9. Reglas de Contextualización Local — R-CTX

> **R-CTX-01 (realidad local).** Los ejemplos, analogías y escenarios deben responder a la realidad cotidiana de los estudiantes de Guacarí y del Valle del Cauca. Se deben evitar referentes que no existen en el entorno local o regional (por ejemplo, el metro de una gran ciudad). Se prefieren analogías con elementos presentes en el municipio (molino de agua, nevera, herramientas locales).
>
> **R-CTX-02 (Industria local).** Cuando se aborden aplicaciones industriales o de automatización, se deben priorizar ejemplos del contexto regional (por ejemplo, ingenios azucareros del Valle del Cauca) antes que ejemplos extranjeros (como Singapur o ciudades de otros continentes).

---

## 10. Reglas de Rigor Físico-Técnico — R-FIS

> **R-FIS-01 (exactitud conceptual).** Los conceptos de física y electrónica deben ser exactos. En transistores BJT NPN como conmutador, la corriente principal de carga entra por el **Colector** ($I_C$) y sale por el **Emisor** ($I_E$).
>
> **R-FIS-02 (realidad comercial).** Queda prohibido solicitar "pilas de 3V o 5V" (las de 5V no existen en el comercio). En su lugar, se debe guiar al estudiante a usar portapilas AA (3 V o 4,5 V), pila de botón (3 V) o cargador USB de 5 V. Para chips 74xx, se debe exigir el uso de un regulador 7805 o un cargador USB, nunca una pila de 9 V directa.

---

## 11. Reglas de Diseño Didáctico — R-DID

> **R-DID-01 (temporalización explícita).** Todos los talleres deben dividirse explícitamente en "Semana 1" y "Semana 2" (o "Semana 3" para 11°), indicando qué se hace en cada una.
>
> **R-DID-02 (andamiaje preventivo).** Si un componente del kit (ej. pulsador de 4 patas) requiere una conexión específica (diagonal) que se explicará a fondo en un grado posterior, se debe incluir una nota preventiva breve en los grados anteriores que lo usen, para evitar frustración técnica.
>
> **R-DID-03 (escalabilidad).** Si se presentan ejemplos con mayor cantidad de componentes (ej. 4 LEDs en lugar de 3) o componentes de grados superiores (ej. interruptores DIP), se debe aclarar que es un "reto extra" o "escalabilidad" del concepto, para que el estudiante no sienta que el taller original cambió.

---

## 12. Reglas Editoriales y de Estilo — R-EDIT

> **R-EDIT-01 (Normas ortotipográficas).** Los valores numéricos con decimales deben usar la **coma** como separador decimal (ej. `4,5 V`). Siempre debe existir un **espacio** entre el valor numérico y el símbolo de la unidad (ej. `3 V`, `110 V`, `330 Ω`). Se prohíbe el uso de punto decimal o la ausencia de espacio (ej. `4.5V`).
>
> **R-EDIT-02 (Revisión de duplicidad).** Al redactar los mensajes para la familia o los cierres reflexivos, se debe verificar que el texto del `index.html` (recordatorio general) y el de cada `gradoX.html` (mensaje específico) no compartan la misma estructura, gancho o frase de cierre. Deben ser complementarios, no repetitivos.

---

## 13. Checklist de Auditoría por Lección

Para cada lección `LN` (N = 1…6) y cada pareja `gradoX.html` + `LNP2_gradoX.json`:

| # | Verificación | Regla |
|---|---|---|
| 1 | 16 campos presentes y diligenciados | R-JSON-01, R-JSON-02 |
| 2 | DBA ↔ Evidencia emparejados y evaluables | R-JSON-03 |
| 3 | Macrocompetencia ↔ DBA; Eje ↔ Pregunta | R-JSON-04 |
| 4 | Campo 14 declara semanas (2 o 3) y desglosa actividades | R-JSON-05, R-DID-01 |
| 5 | Recursos citados existen o están como pendientes | R-JSON-06 |
| 6 | Evaluación cubre evidencias y remite al Anexo | R-JSON-07, R-FAM-04 |
| 7 | Correspondencia 1:1 entre JSON y HTML | R-HTML-01 |
| 8 | Título coherente JSON ↔ HTML ↔ index | R-HTML-02 |
| 9 | CSS y JS compartidos; botones de lectura | R-HTML-03 |
| 10 | Skip-link y retorno al portal | R-HTML-04 |
| 11 | Sin comentarios dirigidos al docente | R-HTML-05 |
| 12 | Recursos en placeholder o existentes | R-HTML-06 |
| 13 | Sin frases de continuidad ("como viste...") | R-HTML-07 |
| 14 | Cada tarjeta cierra con "Para concluir" y pregunta, sin "Puente hacia la IA" | R-HTML-08 |
| 15 | Miradas reales según lección (6 o 5) | R-NAV-01, R-NAV-02 |
| 16 | `.nav-estaciones` omite grado actual y usa `nav-intro-gN` | R-NAV-03, R-NAV-04 |
| 17 | Retorno al portal de la lección | R-NAV-05 |
| 18 | Línea de tiempo solo en lección de cierre | R-CIE-01, R-CIE-02 |
| 19 | Figuras numeradas y con caption canónica | R-FIG-01, R-FIG-04 |
| 20 | Partes (a)/(b) rotuladas si aplica | R-FIG-02 |
| 21 | Renumeración al insertar figuras | R-FIG-03 |
| 22 | Generación de imágenes IA con instrucciones claras y sin texto | R-FIG-05 |
| 23 | "Episodio N" coincide con número de lección | R-AUD-01, R-AUD-02, R-AUD-03 |
| 24 | Nota a la familia es invitación, no verificación | R-FAM-01 |
| 25 | Taller del index es genérico y de baja barrera | R-FAM-02 |
| 26 | Nota a la familia diversa (no plantilla) | R-FAM-03 |
| 27 | Recordatorio para familias en el portal | R-FAM-05 |
| 28 | Bloque de seguridad antes del procedimiento | R-SEG-01 |
| 29 | Bloque de seguridad completo (EPP, ESD, emergencia) | R-SEG-02, R-SEG-03, R-SEG-04 |
| 30 | Seguridad química (flux/estaño) si aplica | R-SEG-05 |
| 31 | Ejemplos contextualizados a Guacarí/Valle | R-CTX-01, R-CTX-02 |
| 32 | Rigor físico (transistores, fuentes de voltaje) | R-FIS-01, R-FIS-02 |
| 33 | Temporalización semanal explícita | R-DID-01 |
| 34 | Andamiaje preventivo (si aplica) | R-DID-02 |
| 35 | Escalabilidad explicada (si aplica) | R-DID-03 |
| 36 | Coma decimal y espacio en unidades | R-EDIT-01 |
| 37 | Sin duplicidad en mensajes | R-EDIT-02 |

---

## 14. Control de Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0 | Nov 2026 | Consolidación inicial de R-JSON, R-HTML, R-NAV, R-CIE, R-FIG, R-AUD, R-FAM. |
| 2.0 | Nov 2026 | Incorporación de R-SEG, R-CTX, R-FIS, R-DID, R-HTML-07 y R-HTML-08. |
| 3.0 | Nov 2026 | Incorporación de R-EDIT (coma decimal), R-FAM-05 (recordatorio portal), R-SEG-05 (seguridad química), R-CTX-02 (industria local), R-FIG-05 (generación IA), R-DID-03 (escalabilidad) y prohibición explícita de "Puente hacia la IA". Checklist ampliado a 37 puntos. |

---

*Documento elaborado por el Prof. José Vicente Concha Escobar como parte del proceso de auditoría y mejoramiento continuo de las rutas multigrado de Tecnología e Informática. Se recomienda revisarlo al inicio de cada periodo académico y actualizarlo cuando se incorporen nuevas lecciones o se detecten nuevas necesidades de sincronización.*