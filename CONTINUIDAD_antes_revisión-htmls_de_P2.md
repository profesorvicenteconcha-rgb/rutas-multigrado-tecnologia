# Brief de continuidad — Proyecto rutas-multigrado-tecnologia

**Instrucciones para retomar el trabajo en una nueva conversación.**
**Copia y pega este documento al inicio de una nueva conversación con el asistente.**

**Última actualización:** noviembre de 2026
**Versión:** 2.0

---

## 1. Contexto del proyecto

- **Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra (Guacarí, Valle del Cauca, Colombia).
- **Área:** Tecnología e Informática, grados 6° a 11°.
- **Docente:** José Vicente Concha Escobar.
- **Repositorio local:** `C:\Users\Gilberto Concha E\OneDrive\Documentos\rutas-multigrado-tecnologia`.
- **Publicación:** GitHub Pages.
- **Documento base:** `PLAN_DE_AREA_GLOBAL_2027_v13.md`.
- **Sistema HTML:** lecciones organizadas en rutas multigrado (`index.html` + `grado6.html` a `grado11.html`), con CSS común (`css/styles.css`).
- **Reglas consolidadas:** `reglas_redaccion.md` (v3, noviembre de 2026).
- **Planes de aula:** formato JSON de 16 campos inmodificables, organizados en `planes_aula/` con prefijo `L[#]P[#]_grado[#].json`.
- **Artefacto de auditoría:** `planes_aula/AUDITORIA_[CÓDIGO].md` por cada lección.
- **Protocolo de producción:** `PROTOCOLO_PRODUCCION_LECCION.md`.
- **Mejoramiento continuo:** `MEJORAMIENTO_CONTINUO.md`.

---

## 2. Estado actual

### 2.1. Periodo 1 (P1) — cerrado
- 5 lecciones por grado (6°, 7°, 8°, 10°) + lecciones propias de 9° y 11°.
- HTML implementados y publicados.
- Conexiones con IA en 20 lecciones (matriz C.6.8).
- Planes de aula elaborados.

### 2.2. Periodo 2 (P2) — en construcción

| Lección | 6° | 7° | 8° | 9° | 10° | 11° |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **L1** | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML |
| **L2** | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML | ✅ JSON + HTML |
| **L3** | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ |
| **L4** | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ |
| **L5** | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ |
| **L6** | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ | ⏸️ |

### 2.3. Periodo 3 (P3) — sin iniciar

---

## 3. Decisiones adoptadas (no volver a discutir)

### 3.1. Sobre los puentes de IA
- **6°, 7°, 8°:** no se usan puentes de IA. Solo bloque formal al final. (Regla 3.28)
- **10°:** se evalúa caso por caso.
- **9° y 11°:** se decide caso por caso.

### 3.2. Sobre los puentes hacia la PCB (proyecto final)
- **No se eliminan, se reformulan.** Deben señalar la contribución de la lección al proyecto final **sin nombrar** "Lección 6", "Taller Final", "Semana 11", "Laboratorio Integrador", "PCB" ni "SMD".
- **Fórmula permitida:** *"Esto que aprendiste aquí te sirve para [X], porque cuando diseñes una placa de fabricación real vas a necesitar [Y]."*

### 3.3. Sobre la navegación
- **5 botones** en todas las lecciones (sin enlazar al grado actual).
- **9°:** emoji 🌐 + color teal `#0d9488`.
- **11°:** emoji 🔴 + color rojo `#dc2626`.
- **Última lección del periodo (L6 P2, L5 P3):** tendrá una diferencia (botón de cierre). Pendiente de definir.

### 3.4. Sobre los nombres de 9° y 11° en L1 P2
- **9°:** "El jurado de las compuertas" · subtítulo "El inicio de la mirada sistémica".
- **11°:** "El límite de la fuerza bruta" · subtítulo "El umbral de la mirada experta".

### 3.5. Sobre las palabras clave (matriz C.6.10)
- **6°:** decisión · **7°:** reposo · **8°:** contacto · **9°:** sistema · **10°:** transistor · **11°:** axioma.

### 3.6. Sobre los tipos de pregunta (tabla 3.5)
- **6°:** Predicción · **7°:** Comparación · **8°:** Causa · **9°:** Integración · **10°:** Compromiso · **11°:** Síntesis.

### 3.7. Sobre el conteo de semanas en los JSON
- **Por periodo** (semana 1, no 14).

### 3.8. Sobre los planes de aula JSON
- Los 16 campos son inmodificables.
- El nombre de la lección va en `GradoPlanAula` con el formato: `"[Grado] ([#]) — [Código]: [Título]"`.
- El subtítulo de cierre va al final de `PeriodoPlanAula`.
- La evaluación debe mapear explícitamente a ZETI (60/15/15/10) y remitir a los 15 descriptores (C.10.2).
- La coevaluación se liga al Desempeño Social (15%).
- La nota metodológica del aula invertida está separada con ⚠️ (solo 10° y 11°).
- La nota de seguridad (⚠️) va después de la lista de materiales (Regla 11).

### 3.9. Sobre los artefactos de auditoría
- Cada lección tiene un `AUDITORIA_[CÓDIGO].md`.
- Plantilla reutilizable en `planes_aula/_PLANTILLA_AUDITORIA.md`.
- Los JSON se guardan en `planes_aula/[CÓDIGO]_grado[#].json`.

### 3.10. Sobre el minuteo en planes de aula
- **Prohibido** asignar minutos a las actividades ("10 min de apertura").
- **Correcto** distribuir el trabajo por semanas ("SEMANA 1: …", "SEMANA 2: …").
- Aplica a los JSON y a los HTML. Ver Regla 12.

### 3.11. Sobre la accesibilidad
- La Guía PDF es la transcripción de la lección.
- No se incrusta en el HTML porque su extensión compite con el contenido.
- Se ofrece como descarga desde el `top-nav-bar` y desde el bloque del podcast.
- Se añade el skip link al inicio del `<body>`. Ver Regla 13.

### 3.12. Sobre los recursos
- Las 5 micro:bits son de propiedad personal de los docentes.
- El P3 prioriza el simulador de MakeCode y usa el hardware rotativo.
- La placa perforada (perfboard) es la alternativa a la PCB cuando no hay fábrica.
- El Punto Digital es la alternativa para estudiantes sin dispositivo o conectividad. Ver Regla 3.23.

### 3.13. Sobre la accesibilidad y la lectura por voz (TTS)
* Todas las lecciones incluyen el botón `"🔊 Escuchar"` en el `top-nav-bar`.
* El código está centralizado en `js/lector.js`.
* El reproductor permite pausar (`⏸️ Pausar`), reanudar (`▶️ Continuar`) y detener (`⏹️ Detener`) la lectura.
* Lee únicamente el contenido de la etiqueta `<main>` e ignora los emojis.
* Es una medida de accesibilidad e inclusión (Regla 14).

### 3.14. Sobre los simuladores y tolerancias (Regla 15)
- **Búsqueda en español:** Los estudiantes deben buscar los componentes en español en Tinkercad para evitar que el simulador arrastre cables o componentes agrupados.
- **Tolerancia comercial:** En los cálculos, siempre se aproxima al valor comercial superior (nunca al inferior) para evitar sobrecargas.
- **Eficiencia energética:** Se debe enseñar el cálculo de la potencia disipada (P = V × I) y la diferencia de eficiencia entre el LED real y el del simulador.

### 3.15. Sobre la Estructura Curricular de los Talleres
- **Progresión de complejidad:** El taller de 7° no puede ser inferior al de 6°. Por lo tanto, 7° avanza de un solo LED a un sistema de 4 LEDs en paralelo, introduciendo el cálculo de resistencias individuales y el concepto de tolerancia y eficiencia.

### 3.16. Sobre los simuladores y tolerancias (Regla 15)
- **Búsqueda en español:** Los estudiantes deben buscar los componentes en español en Tinkercad para evitar que el simulador arrastre cables o componentes agrupados.
- **Tolerancia comercial:** En los cálculos de resistencias, siempre se aproxima al valor comercial superior (nunca al inferior) para evitar sobrecargas.
- **Modelo vs. Realidad:** Cuando el modelo matemático del simulador difiera del comportamiento físico real (ej. el voltaje del LED verde o la ausencia del chip 7407), se debe incluir una nota técnica explicativa.

### 3.17. Sobre la Estructura Curricular de los Talleres
- **Progresión de complejidad:** Los talleres deben escalar en dificultad. El de 7° avanza de un solo LED a un sistema de 4 LEDs en paralelo, introduciendo tolerancias y eficiencia.
- **Chips 74xx:** Se introducen formalmente en 9° L1 (7408 y 7432) y se profundiza en su estructura interna en 11° L2 (7404 y 7407/7408).

### 3.18. Sobre el uso del TTS (Lector de voz)
- El código está centralizado en `js/lector.js`. 
- Usa la API `SpeechSynthesis` del navegador.
- Se agregaron botones de **Pausa/Reanudación** (`btn-leer`) y **Detener** (`btn-detener`) en el `top-nav-bar`.
- Es obligatorio incluir la etiqueta `<script src="../js/lector.js"></script>` antes de cerrar el `</main>` en todos los HTML.

---

## 4. Reglas críticas (resumen operativo)

El detalle completo está en `reglas_redaccion.md`. Aquí solo lo esencial.

### 4.1. Autonomía
- Nada de "como viste en la lección anterior", "hasta ahora has", "ya sabes que".
- Sí se permite "como viste en esta misma lección".
- No prometer contenido futuro.

### 4.2. Español
- "Hoja de datos" antes que *datasheet*.
- Términos técnicos definidos en su primera aparición.
- Vocabulario colombiano (válvula cheque, no de retención).

### 4.3. Conexión con IA
- Bloque formal al final, entre podcast y cierre metacognitivo.
- Términos definidos en la primera aparición.
- Pregunta del tipo asignado al grado.
- Advertencia al docente en comentario HTML.
- No adelantar contenidos de lecciones posteriores (regla posicional: L[n] no adelanta L[n+1]).
- No repetir lo que ya dice una card del cuerpo.

### 4.4. Cierre metacognitivo
- Dos bloques separados: "Sobre lo que aprendiste" y "Sobre tu proceso".
- No preguntar por la infografía, el podcast ni otros materiales.

### 4.5. Seguridad (Regla 11)
- Si hay cortes, pelado de cables, soldadura o gases: nota de seguridad después de materiales.
- Clase `.nota-seguridad`.

### 4.6. Actividades familiares (Regla 8)
- Sin firmas, sin certificaciones, sin "confirmo que trabajamos juntos".
- Solo nota narrativa del estudiante.

### 4.7. Nivelación (Regla 10)
- A petición del estudiante o sus cuidadores.
- No obligatoria, no sancionatoria.

### 4.8. No minuteo (Regla 12)
- Prohibido asignar minutos a las actividades.
- Correcto distribuir el trabajo por semanas.
- Aplica a JSON y HTML.

### 4.9. Accesibilidad (Regla 13)
- Skip link, alt en imágenes, aria-label en botones con emoji.
- Descarga de audio en el podcast.
- La Guía PDF es la transcripción descargable.

### 4.10. Accesibilidad y TTS (Reglas 13 y 14)
- Todos los HTML deben incluir el botón de lectura por voz (`js/lector.js`) con funciones de pausa y reanudación.
- El botón de lectura va en el `top-nav-bar` y lee solo el contenido de `<main>`.

### 4.11. Rigor en Simuladores (Regla 15)
- Buscar componentes en español en Tinkercad.
- Calcular resistencias aproximando siempre al valor comercial superior.
- Explicar la diferencia entre el modelo del simulador y el componente real.

---

## 5. Pendientes inmediatos

| # | Pendiente | Prioridad |
| :---: | :--- | :---: |
| 1 | **Iniciar la L3 P2** (recibir HTMLs, auditar JSONs, aplicar protocolo). | Alta |
| 2 | Crear las imágenes y audios pendientes de la L2 P2 (especialmente el 7404 y 7408 de 11°, y los 4 LEDs de 7°). | Media |
| 3 | Actualizar el portal principal (raíz) a 6 miradas y agregar el enlace a la L2 P2. | Media |
| 4 | Implementar el botón de lectura por voz (TTS) en los HTML del P1 (deuda técnica de accesibilidad). | Baja |
| 5 | Actualizar el Anexo D (Presupuesto) en el Plan de Área con los nuevos componentes de la L2 P2. | Media |

---

## 6. Deuda técnica conocida

### 6.1. En `styles.css`
- `.card.ruta-1` a `.ruta-5` probablemente ya no se usan (requiere revisar el `index.html` raíz).
- Faltan estilos de foco visible (`:focus-visible`) para cumplir WCAG AA.

### 6.2. En los HTML de L1 P2
- Falta el skip link (Regla 13).
- Faltan los enlaces de descarga de audio y guía en el bloque del podcast (Regla 13).
- Faltan las imágenes reales (placeholders con `[PENDIENTE]`).

### 6.3. En los JSON
- Los JSON de L1 P2 9° y 11° usan títulos que ya están en los HTML creados.
- Los planes de aula de L2 P2 9° y 11° aún no existen.

### 6.4. En el portal de L1 P2
- Ya está actualizado a 6 miradas, con Kit de IA y mini-glosario.
- Faltan las imágenes y audios reales.

### 6.5. En los HTML de la L2 P2
- Faltan los archivos reales de imagen (`img/taller_4_leds.png`, `img/taller_11_7404.png`, `img/taller_11_7408.png`, `img/reto_4_ramas.png`). Mientras se crean, se usan los placeholders.
- El script `lector.js` ya está implementado y probado, pero debe replicarse en las nuevas lecciones.

### 6.6. En los JSON de la L2 P2
- Los JSON están completos y mapeados a ZETI.
- Se corrigió la progresión de los chips 74xx (9° los usa en L1; 11° los profundiza en L2).

---

## 7. Cómo proceder en una nueva conversación

### 7.1. Al inicio
El usuario dirá algo como:
> *"Te comparto el [archivo]. Aplica el brief de continuidad."*

El asistente debe:
1. Leer este documento (ya lo tiene en el contexto).
2. Pedir el archivo o los archivos relevantes.
3. Aplicar el protocolo de producción de lecciones.

### 7.2. Para HTML de una nueva lección
1. **Diagnóstico:** tabla de estado por grado (palabra clave, tipo de pregunta, puente de IA, puente hacia PCB).
2. **Observaciones por grado:** referenciar las reglas violadas.
3. **Bloques corregidos:** código HTML listo para insertar.
4. **Ubicación exacta:** qué buscar y dónde reemplazar.
5. **Verificación:** tabla de criterios cumplidos.
6. **Decisiones pendientes:** lo que haya que definir antes de insertar.

### 7.3. Para JSON de una nueva lección
1. Verificar los 16 campos (completitud).
2. Verificar coherencia interna (GradoPlanAula, PeriodoPlanAula, eje, pregunta, DBA, evidencias).
3. Verificar coherencia externa (plan de área, ZETI, matriz C.6.10).
4. Verificar coherencia con las reglas (autonomía, seguridad, familia).
5. Entregar el JSON corregido listo para guardar.
6. Actualizar el artefacto de auditoría con la nueva lección.

### 7.4. Para limpieza de CSS (ya ejecutado, mantener como referencia)
1. **Clases creadas:** `.box-g6` a `.box-g11`, `.placeholder-img`, `.placeholder-g6` a `.placeholder-g11`, `.nav-intro`, `.btn-tinkercad`.
2. **Variables agregadas:** `--c-g9`, `--c-g11`.
3. **Clase de seguridad:** `.nota-seguridad`.
4. **Botones:** Se eliminó el duplicado de `.btn-mini-doc`.
5. **Pendiente:** Validar con W3C CSS Validator y migrar estilos inline restantes (prioridad baja).

### 7.5. Para probar el lector de voz (TTS)
1. Abrir el HTML en un navegador (Chrome o Safari).
2. Hacer clic en el botón "🔊 Escuchar" en la barra superior.
3. Verificar que el botón cambia a "⏸️ Pausar" y aparece el botón "⏹️ Detener".
4. Si el navegador no soporta la síntesis de voz, el botón se oculta automáticamente.
5. Recordar que el archivo `js/lector.js` debe estar enlazado antes de cerrar el `</main>`.

---

## 8. Archivos clave del repositorio

| Archivo | Contenido |
| :--- | :--- |
| `PLAN_DE_AREA_GLOBAL_2027_v13.md` | Plan de área completo. |
| `reglas_redaccion.md` | Reglas consolidadas (v3). |
| `CONTINUIDAD.md` | Este documento. |
| `PROTOCOLO_PRODUCCION_LECCION.md` | Protocolo de producción. |
| `MEJORAMIENTO_CONTINUO.md` | Ciclo PHVA e indicadores. |
| `README.md` | Pendiente de actualizar con la estructura del proyecto. |
| `css/styles.css` | Hoja de estilos común. |
| `planes_aula/_PLANTILLA_AUDITORIA.md` | Plantilla vacía de auditoría. |
| `planes_aula/[CÓDIGO]_grado[#].json` | Planes de aula por lección y grado. |
| `planes_aula/AUDITORIA_[CÓDIGO].md` | Artefacto de auditoría por lección. |

---

## 9. Instrucción final para el asistente

Al recibir este documento y un archivo nuevo:

1. No asumas que el archivo está correcto. Aplica el diagnóstico primero.
2. Cita la regla específica que se viola.
3. Entrega el bloque corregido listo para copiar y pegar.
4. Señala la ubicación exacta.
5. Verifica que los cambios cumplen los criterios.
6. Documenta las decisiones pendientes, no las tomes por tu cuenta.