# REGLAS DE AUDITORÍA Y REDACCIÓN PARA LAS RUTAS MULTIGRADO

**Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra
**Área:** Tecnología e Informática
**Docente:** José Vicente Concha Escobar
**Versión:** 1.0 — Noviembre de 2026
**Ámbito:** Lecciones del segundo periodo 2027 (grados 6° a 11°) y posteriores.
**Complementa:** `reglas_redaccion.md` (reglas generales de redacción y estilo).

---

## 0. Propósito

Este documento consolida las reglas de auditoría y redacción que garantizan la
**sincronización formal** entre los tres artefactos de cada lección:

1. El plan de área global (`PLAN_DE_AREA_GLOBAL_2027_v13.md`).
2. El plan de aula por grado (`json_lN_p2/LNP2_gradoN.json`, 16 campos fijos).
3. La implementación web (`periodo2_leccionN/index.html` + `gradoX.html`).

Las reglas se agrupan por familia (R-JSON, R-HTML, R-NAV, R-CIE, R-FIG, R-AUD,
R-FAM) y cada una indica su criterio de verificación.

---

## 1. Reglas sobre los planes de aula (JSON) — R-JSON

> **R-JSON-01.** El JSON debe contener exactamente los **16 campos** definidos
> por el formato `formatoParaDiligenciar.docm`. No se añaden, renombran ni
> eliminan campos, por disposición de la Secretaría de Educación Departamental
> del Valle y de la ENS.
>
> **R-JSON-02.** Cada campo debe estar diligenciado (no vacío). Si un campo no
> aplica en una lección, se escribe explícitamente la razón.
>
> **R-JSON-03.** Los campos `DBAiPlanAula` y `EvidenciaAprendizajeiPlanAula` (para
> i = 1, 2, 3) deben estar emparejados: cada DBA tiene su evidencia, y cada
> evidencia es evaluable (verbo observable).
>
> **R-JSON-04.** `MacroCompetenciaPlanAula` debe contener o englobar los tres
> DBA. `EjeGeneradorPlanAula` y `PreguntaProblematizadoraPlanAula` deben tener
> hilo lógico entre sí y con la actividad de la lección.
>
> **R-JSON-05.** `ExploracionSaberesPreviosPlanAula` es el campo que absorbe,
> además de los saberes previos, la **síntesis de las actividades semanales**
> del taller. Debe declarar explícitamente el número de semanas:
> - Grados 6° a 10°: **2 semanas** por lección.
> - Grado 11°: **3 semanas** por lección.
>
> **R-JSON-06.** `RecursosPlanAula` debe citar solo recursos que existan o que
> estén declarados como pendientes. Los recursos citados y no existentes se
> marcan como "⚠️ pendiente de implementación".
>
> **R-JSON-07.** `EvaluacionPlanAula` debe cubrir las tres evidencias y
> estructurarse en: formativa, acompañamiento familiar, metacognitiva, sumativa,
> coevaluación y registro ZETI. La mención al acompañamiento familiar debe
> remitir al Anexo Pedagógico (secciones 2 y 5).

---

## 2. Reglas sobre los HTML — R-HTML

> **R-HTML-01.** Cada HTML de grado debe consumir los 16 campos del JSON
> correspondiente, con correspondencia 1:1 (aunque el HTML use texto visible o
> `data-*`). No debe haber campos huérfanos ni faltantes.
>
> **R-HTML-02.** El `<h1>` del HTML debe coincidir con el título de la mirada
> declarado en el JSON (`GradoPlanAula`, parte después del guion) y con el
> título del grid del `index.html`.
>
> **R-HTML-03.** El HTML debe cargar la hoja `../css/styles.css` y el script
> `../js/lector.js`. Los botones `#btn-leer` y `#btn-detener` deben existir
> (el script se auto-desactiva si no están, pero la convención es incluirlos).
>
> **R-HTML-04.** El HTML debe incluir el `skip-link` de accesibilidad y el
> enlace de retorno al portal de la lección (`index.html`).
>
> **R-HTML-05.** No se incluyen **comentarios dirigidos al docente** dentro del
> HTML. Las orientaciones docentes viven en `ORIENTACIONES_DOCENTE_P2.md`.
>
> **R-HTML-06.** Los recursos citados (imágenes, pdf, audio) deben existir o
> estar en el patrón de placeholder ("📸 Imagen en preparación"). Los enlaces a
> pdf/audio pueden apuntar a archivos aún no creados (404 temporal aceptado
> durante el desarrollo), sin necesidad de modificar el HTML cuando se
> implementen.

> **R-HTML-07.** La máxima debe ser 'cada lección es un universo autocontenido'. Si un estudiante llega de > otra institución a mitad de periodo, o simplemente se distrajo en la clase anterior, frases como 'como > viste en esta misma lección' o "recuerda que en la clase pasada" le hacen sentir que está llegando > > > tarde o que le falta un pedazo de la historia.

> Para resolver esto, en lugar de remitir a lo ya visto, volvemos a explicar el concepto de forma breve > en el momento en que se necesita, con un tono acogedor. Es una técnica de andamiaje (scaffolding) y de > redundancia intencional.

> **R-HTML-08.** (Cierre de tarjeta). Para evitar la duplicidad del bloque "Conexión con la IA" (que se reserva exclusivamente para el bloque global antes del cierre metacognitivo), cada tarjeta de contenido principal dentro de un gradoX.html debe cerrar con un recuadro highlight-box propio que contenga:

Un 📌 Para concluir (una síntesis de la idea clave de esa tarjeta).

Una ❓ Pregunta para tu bitácora (una pregunta abierta que invite a la reflexión autorregulada).

---

## 3. Reglas de navegación — R-NAV

> **R-NAV-01.** En las lecciones **L1, L2 y L3** existen **seis miradas reales**
> (`grado6.html` … `grado11.html`).
>
> **R-NAV-02.** En las lecciones **L4, L5 y L6** existen **cinco miradas reales**
> (6° a 10°). El grado 11° **no** tiene HTML en esas lecciones; en su lugar, el
> `index.html` debe incluir un **enlace de continuidad** a la L3 del grado 11°
> (`../periodo2_leccion3/grado11.html`), rotulado como cierre del periodo para
> ese grado. Esto preserva la UX de seis colores sin inventar contenido.
>
> **R-NAV-03.** Cada `gradoX.html` debe incluir el bloque `.nav-estaciones` que
> permite saltar a las otras miradas de la misma lección, **omitiendo el botón
> del grado actual**.
>
> **R-NAV-04.** El intro de `.nav-estaciones` debe usar la clase
> `nav-intro nav-intro-gN` (definida en el CSS), no estilos en línea.
>
> **R-NAV-05.** El `index.html` de cada lección enlaza a `../index.html` (portal
> raíz) y cada `gradoX.html` enlaza a `index.html` (portal de la lección).

---

## 4. Reglas de cierre de periodo — R-CIE

> **R-CIE-01.** El cierre del segundo periodo ocurre en la **lección 6** para
> los grados 6° a 10°, y en la **lección 3** para el grado 11°.
>
> **R-CIE-02.** Solo en la lección de cierre, cada `gradoX.html` incluye la
> **Línea de tiempo del Segundo Periodo** (repaso de las lecciones vistas por
> ese grado). En las demás lecciones, la línea de tiempo **no** se incluye.
>
> **R-CIE-03.** La lección de cierre debe conservar la navegación entre miradas
> (R-NAV-03) además de la línea de tiempo.

---

## 5. Reglas de figuras — R-FIG

> **R-FIG-01 (secuencia única).** Cada figura lleva un número secuencial dentro
> de la lección (`Fig. 1`, `Fig. 2`, …), independientemente del grado. El
> número **no se reutiliza** ni se reinicia por grado: la secuencia es única
> por lección.
>
> **R-FIG-02 (partes a/b).** Si una imagen contiene dos partes complementarias
> (a) y (b) que deben verse juntas, **la imagen misma debe rotularlas** como
> "(a)" y "(b)" en su diseño. El HTML las referencia como "Fig. N" y la caption
> explica las partes. No se usan subíndices tipo "Fig. 2b" ni "Fig. 3 bis".
>
> **R-FIG-03 (renumeración).** Al insertar una figura nueva en medio de la
> secuencia, se renumeran las posteriores y se actualizan todas las referencias
> en el texto, captions y navegación.
>
> **R-FIG-04 (caption canónica).** Cada figura debe tener:
> - `alt` descriptivo.
> - `<figcaption>` con el número **al inicio**, en negrita: `<strong>Fig. N:</strong> descripción`.
> - Enlace de ampliación (`target="_blank" rel="noopener"`) si aplica.

---

## 6. Reglas de audio — R-AUD

> **R-AUD-01 (número de episodio).** El rótulo del podcast debe decir
> **"Episodio N"**, donde **N = número de la lección** (L1 → Episodio 1;
> L2 → Episodio 2; …), **no** el número de grado ni un contador independiente.
>
> **R-AUD-02 (consistencia archivo/rótulo).** El nombre del archivo
> (`audio/gradoN.mp3`) y el rótulo visible ("Episodio N") deben ser
> consistentes con la lección en que se insertan.
>
> **R-AUD-03 (un episodio por grado).** Si en una lección hay un solo podcast
> por grado, todos los grados de esa lección comparten el mismo número de
> episodio (= número de lección).

---

## 7. Reglas de acompañamiento familiar — R-FAM

> **R-FAM-01 (tono).** La nota a la familia debe ser una **invitación casual**,
> no una imposición. Debe invitar a conversar, no a verificar. No debe pedir
> firma, ni "evidencia", ni "confirmación". Debe respetar la diversidad de
> configuraciones familiares (no asumir "padres", sino "cuidadores, familia o
> amigos").
>
> **R-FAM-02 (taller del index).** El taller compartido del `index.html` debe
> ser **genérico y de baja barrera de entrada**: pensado para alguien sin
> experiencia ni conocimientos previos, suficientemente amplio para cubrir
> todos los grados, y tan sencillo que cualquiera pueda hacerlo. Su objetivo no
> es enseñar electrónica, sino **provocar la conversación y el pensamiento
> crítico** del estudiante.
>
> **R-FAM-03 (diversidad de voz).** Cada nota a la familia debe:
> - Abrir con un gancho distinto (una pregunta cotidiana, una anécdota, un
>   escenario, una curiosidad).
> - Usar un registro adecuado al grado (más lúdico en 6°–7°, más reflexivo en
>   8°–9°, más analítico en 10°–11°).
> - Cerrar con una invitación abierta, no con una instrucción.
> - **No repetir** las fórmulas "Pídale a su hijo/a que le explique…",
>   "No se requiere firma" ni "No hay tarea" de forma idéntica en los seis
>   grados. La idea de "sin firma" se puede decir de formas distintas.
> - Evitar la estructura "formato rígido de tres líneas". Cada nota debe tener
>   una extensión y un ritmo propios.
>
> **R-FAM-04 (referencia al Anexo).** Las notas a la familia y el bloque de
> acompañamiento familiar en `EvaluacionPlanAula` remiten al Anexo Pedagógico
> ("El acompañamiento familiar como conversación, no como verificación",
> secciones 2 y 5). No se certifica, no se firma, no se delega la validación
> del aprendizaje en el adulto.

## 8. Reglas de Seguridad y autocidado

Incorporo al documento REGLAS_AUDITORIA_Y_REDACCION.md una nueva familia de reglas:

R-SEG-01 (ubicación del bloque). En cada taller que implique manipulación de componentes, corte, soldadura o energía, el bloque .nota-seguridad debe ubicarse después de la lista de materiales y antes del procedimiento. Nunca al final del taller ni como apéndice.

R-SEG-02 (contenido mínimo). El bloque debe cubrir, según el caso:

EPP: gafas de protección (si hay corte), guantes (si hay calor o químicos), cabello recogido y ropa ajustada.

Ventilación: extractores o ventilación cruzada (si hay soldadura o flux).

Extintor ABC y botiquín: visibles y accesibles en el aula.

Cautín: supervisión directa del docente, sujeción como lápiz, base de apoyo, apagado por el docente.

Riesgo eléctrico: verificación de cortocircuitos con multímetro antes de energizar, uso de 3V/5V (o 9V con regulador), prohibición de voltajes de pared (110V/220V).

ESD: descarga de estática antes de tocar chips 74xx o componentes SMD, no tocar las patitas con los dedos.

Protocolo de emergencia: quemaduras (agua fría 10 min, sin hielo ni ungüentos), salpicaduras en ojos (agua 15 min), cortocircuito o humo (desconectar y ventilar).

R-SEG-03 (tono). El bloque no se redacta como advertencia alarmista, sino como principio de autocuidado: "aprender a usar la tecnología también implica aprender a protegerse". Debe ser claro, breve y accionable.

R-SEG-04 (trazabilidad). El bloque remite al D.3 del Plan de Área (SG-SST, Decreto 1072 de 2015, Resolución 0312 de 2019) y al Anexo Pedagógico cuando corresponda. No se inventan normas: se citan las institucionales.

## Reglas de Contextualización local

R-CTX-01 (Contextualización local). Los ejemplos, analogías y escenarios utilizados en las lecciones deben responder a la realidad cotidiana de los estudiantes de Guacarí y del Valle del Cauca. Se deben evitar referentes que no existen en el entorno local o regional (por ejemplo, el metro de una gran ciudad) si con ello se puede generar una barrera de comprensión. Se prefieren analogías con elementos presentes en el municipio (herramientas, oficios locales, naturaleza, medios de transporte comunes, etc.).
---

## 9. Checklist de auditoría por lección

Para cada lección `LN` (N = 1…6) y cada pareja `gradoX.html` + `LNP2_gradoX.json`:

| # | Verificación | Regla |
|---|---|---|
| 1 | 16 campos presentes y diligenciados | R-JSON-01, R-JSON-02 |
| 2 | DBA ↔ Evidencia emparejados y evaluables | R-JSON-03 |
| 3 | Macrocompetencia ↔ DBA; Eje ↔ Pregunta | R-JSON-04 |
| 4 | Campo 14 declara 2 o 3 semanas según grado | R-JSON-05 |
| 5 | Recursos citados existen o están como pendientes | R-JSON-06 |
| 6 | Evaluación cubre las tres evidencias y remite al Anexo | R-JSON-07, R-FAM-04 |
| 7 | Correspondencia 1:1 entre JSON y HTML | R-HTML-01 |
| 8 | Título coherente JSON ↔ HTML ↔ index | R-HTML-02 |
| 9 | CSS y JS compartidos; botones de lectura | R-HTML-03 |
| 10 | Skip-link y retorno al portal | R-HTML-04 |
| 11 | Sin comentarios dirigidos al docente | R-HTML-05 |
| 12 | Recursos en placeholder o existentes | R-HTML-06 |
| 13 | Miradas reales según lección (6 o 5) | R-NAV-01, R-NAV-02 |
| 14 | `.nav-estaciones` omite el grado actual y usa `nav-intro-gN` | R-NAV-03, R-NAV-04 |
| 15 | Retorno al portal de la lección | R-NAV-05 |
| 16 | Línea de tiempo solo en lección de cierre | R-CIE-01, R-CIE-02 |
| 17 | Figuras numeradas secuencialmente y con caption canónica | R-FIG-01, R-FIG-04 |
| 18 | Partes (a)/(b) rotuladas en la imagen si aplica | R-FIG-02 |
| 19 | Renumeración al insertar figuras | R-FIG-03 |
| 20 | "Episodio N" coincide con el número de lección | R-AUD-01, R-AUD-02, R-AUD-03 |
| 21 | Nota a la familia es invitación, no verificación | R-FAM-01 |
| 22 | Taller del index es genérico y de baja barrera | R-FAM-02 |
| 23 | Nota a la familia diversa (no plantilla) | R-FAM-03 |

---

## 10. Estructura de carpetas de referencia

rutas-multigrado-tecnologia/
├── .nojekyll
├── index.html ← portal raíz
├── PLAN_DE_AREA_GLOBAL_2027_v13.md
├── reglas_redaccion.md
├── REGLAS_AUDITORIA_Y_REDACCION.md ← este documento
├── ORIENTACIONES_DOCENTE_P2.md
├── anexo_pedagogico_tecnologia_e_informatica.pdf
├── css/
│ └── styles.css
├── js/
│ └── lector.js
├── auditoria/
│ ├── CIERRE_AUDITORIA_L1P2.md
│ └── ...
├── json_l1_p2/ … json_l6_p2/
│ └── LNP2_gradoN.json
├── periodo2_leccion1/ … periodo2_leccion6/
│ ├── index.html
│ ├── grado6.html … grado11.html
│ ├── img/
│ ├── pdf/
│ └── audio/
└── ...

---

## 11. Control de versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0 | Nov 2026 | Consolidación inicial de R-JSON, R-HTML, R-NAV, R-CIE, R-FIG, R-AUD, R-FAM. |

---

*Documento elaborado por el Prof. José Vicente Concha Escobar como parte del
proceso de auditoría y mejoramiento continuo de las rutas multigrado de
Tecnología e Informática. Se recomienda revisarlo al inicio de cada periodo
académico y actualizarlo cuando se incorporen nuevas lecciones o se detecten
nuevas necesidades de sincronización.*