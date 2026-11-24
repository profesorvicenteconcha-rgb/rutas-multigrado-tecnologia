# CONTINUIDAD — Plan de Área de Tecnología e Informática (Periodo 2)

**Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra — Guacarí, Valle del Cauca
**Docente:** José Vicente Concha Escobar
**Repositorio local:** C:\Users\Gilberto Concha E\OneDrive\Documentos\rutas-multigrado-tecnologia
**Publicación:** GitHub Pages
**Última actualización:** 16/11/2026
**Versión del documento:** 1.0

---


## 1. Contexto general

- La institución tiene **3 periodos** al año: P1 (13 semanas), P2 (13 semanas), P3 (12 semanas).
- **Periodo 2:**
  - 6 lecciones para 6°–10° (2 semanas cada una).
  - 3 lecciones para 11° (3 semanas cada una).
- **Intensidad:**
  - 6°–9° → 2 h/semana (cada clase de 55 min).
  - 10° y 11° → 1 h/semana; el **aula invertida** es clave para avanzar.
- Cada lección se implementa como **página web** (`index.html` + `grado6.html` … `grado11.html`) y su plan de aula se guarda en un **JSON de 16 campos** (nombres inmutables, contenido variable).
- Enfoque **STEAM** obligatorio en Tecnología e Informática (plan de área).
- Se busca potenciar en el estudiante la **discusión y el intercambio de ideas** (ver Regla 6 y Anexo A).

---
## 2. Estructura del repositorio

**Raíz del repositorio** (`rutas-multigrado-tecnologia`):

- Carpetas de lecciones: `periodo2_leccion1/` … `periodo2_leccion6/`, `periodo3_leccion1/` … `periodo3_leccion5/`
- Carpetas de JSON: `json_l1_p2/` … `json_l6_p2/`
- Carpetas de apoyo: `auditoria/`, `docs/`, `css/`, `js/`, `planes_aula/`
- Documentos: `CONTINUIDAD.md`, `MEJORAMIENTO_CONTINUO.md`, `PLAN_DE_AREA_GLOBAL_2027_v13.md`, `reglas_redaccion.md`

**Estructura de una lección** (`periodo2_leccionN/`)
periodo2_leccionN/
├── index.html (portal de la lección)
├── grado6.html
├── grado7.html
├── grado8.html
├── grado9.html
├── grado10.html
├── grado11.html
├── audio/ (grado6.mp3 … grado11.mp3)
├── img/ (infografia_gradoN.png, diagramas, etc.)
└── pdf/ (grado6.pdf … grado11.pdf)


**Estructura de los JSON** (`json_lN_p2/`):

json_l1_p2/
├── L1P2_grado6.json
├── L1P2_grado7.json
├── L1P2_grado8.json
├── L1P2_grado9.json
├── L1P2_grado10.json
└── L1P2_grado11.json

## 3. Marco legal y pedagógico (por qué la estructura es así)

- **Ley 115 de 1994, art. 11:** la educación formal se organiza en preescolar, **educación básica** (9 grados: 5 de primaria + 4 de básica secundaria, que son **6°, 7°, 8° y 9°**) y **educación media** (**2 grados: 10° y 11°**). Por tanto, **9° cierra la básica secundaria** y **11° cierra la educación media**.
- **Ley 115, arts. 29–30:** la educación media académica tiene como finalidad **profundizar en un campo específico** del conocimiento, **incorporar la investigación** al proceso cognoscitivo y **preparar para la educación superior y el trabajo**. Sus objetivos incluyen la capacidad reflexiva y crítica.
- **Ley 2481 de 2025:** las Escuelas Normales Superiores pueden ofertar programas de formación docente por ciclos propedéuticos y deben **promover la vocación por la docencia durante todo el proceso formativo**. De ahí la **dimensión normalista** en 11° (preguntas como "¿cómo le explicarías a un estudiante de primaria que 1+1=1?").
- **Ley 2626 de 2026 (Educación Digital):** ordena al MEN diseñar una malla curricular **obligatoria, progresiva y articulada por ciclos**, que integre alfabetización digital, pensamiento computacional, programación, inteligencia artificial, ciencia de datos y ciudadanía digital.
- **Consecuencia para el plan de área:**
  - **6°–9° (básica secundaria):** exploración, analogías concretas, montaje físico, primera abstracción. **9° cierra** consolidando la "mirada sistémica" como puente hacia la media.
  - **10°–11° (media):** profundización, análisis de límites físicos (10°), formalización matemática y verificación (11°). **11° cierra** con la dimensión normalista y la proyección hacia sistemas críticos e IA.

---

## 4. Las 6 reglas de trabajo (no negociables)

1. **Progresión, no repetición.**
   - Texto propio por lección. Si un contenido se retoma, debe hacerse **desde otro ángulo**, con otro texto, otros ejemplos y otras preguntas de cierre.
   - Respetar los ciclos: 6°–9° exploración/concreción; 10°–11° profundización/formalización.
   - 9° y 11° son **lecciones de cierre de ciclo**.

2. **Dato Curioso STEAM obligatorio.**
   - Si una lección no lo tiene preparado, **hay que prepararlo**, no omitirlo.
   - Debe ser **actual**, **sorprendente**, mostrar **aplicaciones reales de T&I** y evidenciar **transversalidad con áreas STEAM** (ciencia, física, matemáticas, arte/diseño, ingeniería).
   - Debe **variar** entre lecciones (no repetir "rayos cósmicos" ni "GaN" ni el mismo tipo de dato).
   - Su **pregunta de cierre asociada** debe existir si y solo si el dato existe.

3. **Comentarios `[PENDIENTE]` de imágenes.**
   - Se conservan hasta que la imagen correspondiente exista e se inserte.
   - No son errores; son marcas de trabajo para saber qué falta.

4. **Cierre metacognitivo.**
   - El título va después de "Cierre" y debe ser **acorde a la lección** (no genérico, no repetido entre grados).
   - Las preguntas deben cubrir **todos los temas tratados** en la lección (Card 1, Card 2, Card 3, Card 4, taller, cápsula histórica, Dato Curioso, conexión IA).
   - **Esquema obligatorio** (tomado de L1 P2):
     ```html
     <section class="cierre-metacognitivo">
       <h3>🧠 Cierre: [título acorde a la lección]</h3>
       <p><strong>Sobre lo que aprendiste:</strong></p>
       <ul>
         <li><strong>[Tema 1]:</strong> ¿[pregunta]? ¿[pregunta]?</li>
         <li><strong>[Tema 2]:</strong> ¿[pregunta]?</li>
         <!-- … todos los temas … -->
         <li><strong>[Dato Curioso STEAM]:</strong> ¿[pregunta]?</li>
         <li><strong>La conexión con la IA:</strong> ¿[pregunta]?</li>
       </ul>
       <p style="margin-top: 1rem;"><strong>Sobre tu proceso:</strong></p>
       <ul>
         <li>¿Qué descubriste hoy que no sabías antes?</li>
         <li>¿Qué fue lo que más te costó entender o hacer?</li>
         <li>¿Para qué te sirve lo que aprendiste hoy fuera del salón?</li>
       </ul>
     </section>

* Ejemplo de ítem:
<li><strong>El puente levadizo:</strong> ¿Por qué un interruptor es como un puente levadizo? ¿Qué pasa con la energía cuando el puente está arriba (circuito abierto)?</li>

1. **Coherencia JSON ↔ HTML.**
   - 16 campos con nombres intactos en los JSON.
   - **Tiempos:** 6°–10° en 2 semanas; 11° en 3 semanas con aula invertida.
   - Episodio del podcast = número de lección (L1 → "Episodio 1"; L2 → "Episodio 2"; etc.).

2. **Discusión e intercambio de ideas como eje transversal.**
   - Toda lección debe incluir al menos un momento deliberativo explícito (debate, contraste de analogías, análisis de un dilema, "¿qué pasaría si…?").
   - Las preguntas de cierre y de taller deben ser abiertas y argumentativas, no de sí/no.
   - El trabajo en equipo (coevaluación) y las audio-guías familiares son espacios de deliberación, no de verificación. No requieren firma.
   - El docente registra en la bitácora la calidad de la argumentación, no solo la respuesta correcta.

## 5. Estado de las lecciones

**L1 P2 — CERRADA** (con correcciones menores pendientes)

* **ArchivoEstadoL1P2_grado6.json … L1P2_grado11.json:** ✅ 6/6 completos, 16 campos intactos
* **index.html:** ✅ completo
* **grado6.html:** ✅ completo *(corregir título de cierre, ver §6)*
* **grado7.html:** ✅ completo
* **grado8.html:** ✅ completo *(ampliar cierre, ver §6)*
* **grado9.html:** ✅ completo *(diferenciar título de cierre)*
* **grado10.html:** ✅ completo *(diferenciar título de cierre)*
* **grado11.html:** ✅ completo *(corregir cápsula histórica y `</div>` sobrante)*

**Correcciones pendientes L1 P2:**
* `[ ]` **grado6.html:** título de cierre acorde a la lección (hoy es "¿Qué descubriste hoy?", genérico).
* `[ ]` **grado8.html:** ampliar el cierre para incluir contactos NO/NC/común, taller (semanas 1 y 2), cápsula IEC/ANSI, Dato Curioso STEAM (GaN) e```markdown
### 5. Estado de las lecciones

**L1 P2 — CERRADA (con correcciones menores pendientes)**

* `ArchivoEstadoL1P2_grado6.json … L1P2_grado11.json`: ✅ 6/6 completos, 16 campos intactos

**L2 P2 — PENDIENTE DE ENVÍO**
* Archivos esperados: `L2P2_grado6.json` … `L2P2_grado11.json`, `index.html`, `grado6.html` … `grado11.html`.
* Episodios: "Episodio 2" en los 6.
* **11°:** 3 semanas, aula invertida. Contenido previsto: involución, unicidad del complemento, buffers, 7404 en serie.
* No repetir el texto de la L1 P2 (axiomas, Huntington desde "el hombre que puso reglas al álgebra").
* Dato Curioso STEAM nuevo y variado en cada grado.

**L3–L6 P2 — PENDIENTES**
*(Se irán documentando a medida que avancemos.)*

## 6. Plantilla de cierre metacognitivo (Regla 4)

<section class="cierre-metacognitivo">
  <h3>🧠 Cierre: [título acorde a la lección]</h3>
  <p><strong>Sobre lo que aprendiste:</strong></p>
  <ul>
    <li><strong>[Tema 1]:</strong> ¿[pregunta]? ¿[pregunta]?</li>
    <li><strong>[Tema 2]:</strong> ¿[pregunta]?</li>
    <li><strong>[Tema 3]:</strong> ¿[pregunta]?</li>
    <li><strong>[Tema 4]:</strong> ¿[pregunta]?</li>
    <li><strong>[Dato Curioso STEAM]:</strong> ¿[pregunta]?</li>
    <li><strong>La conexión con la IA:</strong> ¿[pregunta]?</li>
  </ul>
  <p style="margin-top: 1rem;"><strong>Sobre tu proceso:</strong></p>
  <ul>
    <li>¿Qué descubriste hoy que no sabías antes?</li>
    <li>¿Qué fue lo que más te costó entender o hacer?</li>
    <li>¿Para qué te sirve lo que aprendiste hoy fuera del salón?</li>
  </ul>
</section>

**Grado 6° (L1 P2):** 
  - <li><strong>El puente levadizo:</strong> ¿Por qué un interruptor es como un puente levadizo? ¿Qué pasa con la energía cuando el puente está arriba (circuito abierto)?</li>

## 7. Checklist de revisión para cada lección nueva
**El Dato Curioso STEAM va antes del Repaso visual.**
   - La infografía y el podcast forman un maridaje inseparable (dos lenguajes del mismo resumen).
   - El Dato Curioso STEAM es contenido de actualidad y transversal; va antes del repaso visual, no en medio.
   - El cierre metacognitivo sigue preguntando por el Dato Curioso (aunque físicamente esté antes).
   - Excepción: si el Dato Curioso está integrado dentro de una Card, no se mueve.
* `[ ]` 6 JSON con los 16 campos y nombres intactos.
* `[ ]` 7 HTML completos (sin truncamientos; si es necesario, enviar en dos partes).
* `[ ]` Texto propio, sin repetir lecciones anteriores.
* `[ ]` Progresión por ciclos respetada (9° y 11° cierran ciclo).
* `[ ]` Dato Curioso STEAM presente, actual, variado, con su pregunta de cierre.
* `[ ]` Cierre metacognitivo con título propio y todos los temas cubiertos.
* `[ ]` Comentarios `[PENDIENTE]` de imágenes conservados.
* `[ ]` Episodios = número de lección.
* `[ ]` Tiempos: 6°–10° 2 semanas; 11° 3 semanas.
* `[ ]` Coherencia entre taller y cierre (el cierre no pregunta por temas que no se trataron).
* `[ ]` La lección incluye al menos un momento deliberativo explícito y preguntas de cierre abiertas/argumentativas (Regla 6).


## 8. Pendientes técnicos generales
* `[ ]` Verificar que `pdf/`, `audio/`, `img/` contengan los archivos referenciados por los HTML (`gradoN.pdf`, `gradoN.mp3`, `infografia_gradoN.png`, diagramas, etc.).
* `[ ]` Revisar el título del `index.html` de la L1 P2 ("La Protoboard: El mapa de la ciudad" parece heredado de otra lección; debería reflejar el contenido de la L1 P2: control lógico de la corriente / el interruptor).
* `[ ]` Confirmar que `js/lector.js` y `css/styles.css` estén accesibles desde cada lección (`../js/`, `../css/`).
* `[ ]` Mantener los comentarios `[PENDIENTE]` de imágenes hasta que las imágenes existan.

## 9. Anexo A — Diseño deliberativo por lección (Regla 6)

Para cada lección, verificar que exista al menos uno de estos momentos (idealmente varios):

| Momento | Dónde puede aparecer | Ejemplo L1 P2 |
| :--- | :--- | :--- |
| **Contraste de sentido común** | Apertura o Card 1 | "Abierto/cerrado significan lo contrario" (grado 6) |
| **Dilema o caso con trade-off** | Taller o Card de análisis | Caso del marcapasos (grado 10) |
| **Pregunta que obliga a enseñar** | Cierre o cápsula | "¿Cómo explicarías 1+1=1 a un niño?" (grado 11) |
| **Deliberación entre pares** | Taller (coevaluación) | Rúbrica de colaboración (todos) |
| **Conversación familia** | Audio-guía / info familia | "Escúchalo con un familiar y coméntenlo" (todos) |

**Criterio de calidad:** las preguntas deben obligar a argumentar (`¿por qué?`, `¿cómo lo explicarías?`, `¿en qué se diferencia?`, `¿qué pasaría si…?`), no a responder sí/no.

## 10. Cómo retomar

1. Leer este archivo completo.
2. Revisar §5 (estado) y §7 (checklist).
3. Enviar la lección pendiente siguiendo §7.
4. Aplicar las 6 reglas de §4 en la revisión.
5. Actualizar §5 y §8 al cerrar cada lección.