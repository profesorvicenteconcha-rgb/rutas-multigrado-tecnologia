# CONTINUIDAD DEL PROYECTO: RUTAS MULTIGRADO TECNOLOGÍA E INFORMÁTICA

Este documento es el "cerebro" del proyecto. Contiene la auditoría, las decisiones de diseño y el plan de acción para el Periodo 2. Úsalo al iniciar nuevas conversaciones para no perder el contexto.

## 1. CONTEXTO GENERAL
- **Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra (Guacarí, Valle).
- **Docente:** José Vicente Concha Escobar.
- **Periodo:** Periodo 2 — Año escolar 2027.
- **Estructura:** 6 lecciones (6°-10°), 3 lecciones (11°). Metodología de Aula Invertida. Enfoque IA.
- **Normativa:** Ley 2626 de 2026.

## 2. DECISIONES DE DISEÑO Y PEDAGOGÍA (Acuerdos Finales)

### 2.1. Reglas de Redacción y Formato
- **Autocontención:** Cada lección debe ser autónoma. No usar frases como "como vimos en..." o "en la semana 1...". Si una actividad depende de un dato previo, ese dato debe explicitarse de nuevo.
- **Notación Matemática:** Usar la barra superior para el complemento (ej. \(\bar{A}\)), no el apóstrofo.
- **Coma Decimal:** En español (Colombia), usar la coma para decimales (ej. 4,5 V) y el punto para miles. No usar el punto decimal anglosajón.
- **Sin Minutos:** No usar divisiones de tiempo tipo "en el minuto A se hace X". Describir la secuencia por momentos (Apertura, Desarrollo, Cierre) o por semanas.
- **Sin Negrillas Innecesarias:** No usar negrillas para ratificar cambios o para enfatizar palabras que no lo requieren (ej. "en familia" o "No se requiere firma").
- **JSON sin Minutos:** Los campos `ExploracionSaberesPreviosPlanAula` de los JSON deben reflejar la estructura de momentos (Apertura, Desarrollo, Cierre) y/o semanas, sin minutos.

### 2.2. Progresión de Herramientas (6° a 11°)
- **6° y 7°:** Cinta adhesiva (pegante o de enmascarar) y materiales caseros. No se usa protoboard.
- **8°:** Se introduce la protoboard. La cinta queda como alternativa si no hay protoboard.
- **9°, 10° y 11°:** Protoboard (se asume que ya la conocen).

### 2.3. Estructura del Taller (por Semanas)
- **6° a 10°:** El taller se distribuye en 2 semanas.
- **11°:** El taller se distribuye en 3 semanas.
- **Contenido del taller:** Debe ser un "Tutorial Básico" para padres/acudientes, con instrucciones claras y consejos para buscar componentes en Tinkercad (español primero, inglés después). Tinkercad es un complemento opcional, no el eje del taller.

### 2.4. Navegación y UX
- **Navegación Inferior:** 
  - Usar la clase `.nav-intro` para el texto de transición dinámico (Copy de Cierre).
  - **No incluir el botón de la mirada actual** (evitar autorreferencia). La barra debe mostrar solo las otras miradas.
- **Línea de Tiempo de Repaso:** Implementada al final de la L6 (para 6°-10°) y en la L3 (para 11°), reemplazando la barra de navegación habitual.
- **Portal:** Debe mostrar las seis miradas (incluso si algunas apuntan a otras lecciones o a un "proyecto de síntesis"). El título debe ser coherente con el número de tarjetas (ej. "Seis miradas...").

### 2.5. Enfoque STEAM y Datos Curiosos
- **Ubicación:** El "Dato Curioso STEAM" debe ir **antes del Podcast**, no después del Cierre Metacognitivo (para no romper la señal de "ya terminé").
- **Distribución por Grados (Periodo 2):**
  - **L1 (6°-11°):** Dato sobre el diseño de interruptores (Arte/Ingeniería).
  - **L2:**
    - **6°:** Sensores capacitivos (Biología/Física).
    - **7°:** El silicio y la química de los semiconductores (Química).
    - **8°:** Cargadores GaN (Ingeniería de Materiales).
    - **9°:** Sesgos algorítmicos (Ética/Ciencias Sociales).
    - **10°:** (Pendiente de definir, podría ser Matemáticas/Arte).
    - **11°:** Computación cuántica (Física Cuántica).
  - **L3 (ya implementado):** OLED (8° y 10°).

### 2.6. Cierre Metacognitivo
- **Integralidad:** El cierre debe incluir preguntas que abarquen **todos** los temas de la lección (no solo una parte).
- **Datos STEAM:** Debe incluir una pregunta que conecte el dato curioso con el tema principal.
- **IA:** Debe incluir una pregunta que conecte la lección con la Inteligencia Artificial.

## 3. ESTADO ACTUAL (A 15/11/2026)

### ✅ Completado: Lección 3 (Grados 6°, 7°, 8°, 9°, 10° y 11°)
- Todos los archivos corregidos con las reglas de diseño, talleres por semanas, datos STEAM (OLED en 8° y 10°) y cierres integrales.

### ✅ Completado: Lección 2 (Grados 6°, 7°, 8°, 9°, 10° y 11°)
- Archivos corregidos con talleres por semanas (11° en 3 semanas), sin minutos, con orientación familiar sutil.
- **Pendiente:** Insertar los Datos Curiosos STEAM en los grados 6°, 7°, 8°, 9° y 11° (los textos ya están definidos en este documento).
- **Pendiente:** Ajustar los cierres metacognitivos para incluir los datos STEAM y todos los temas.
- **Pendiente:** Insertar las imágenes de Tinkercad en el grado 11° (ya te entregué el archivo completo, pero debes verificar que las imágenes estén en la carpeta `img/`).

### ⏳ Pendiente Inmediato: Revisión de la Lección 1
- **JSON:** Eliminar los minutos de los campos `ExploracionSaberesPreviosPlanAula` (usar las plantillas de este documento).
- **HTML:** Insertar el Dato Curioso STEAM sobre el diseño de interruptores (Arte/Ingeniería) antes del podcast en todos los grados.
- **Cierre Metacognitivo:** Ajustar para incluir el dato STEAM y todos los temas de la lección.
- **Portal:** Verificar que las seis miradas y el taller compartido estén correctos.

### Pendiente por Hacer (Futuras Sesiones)
- [ ] Revisión de la Lección 1 (JSON, HTML, Cierre, Portal).
- [ ] Insertar datos STEAM en la Lección 2 (6°, 7°, 8°, 9°, 11°).
- [ ] Ajustar cierres de la Lección 2.
- [ ] Corregir Lección 4, 5 y 6 (portal y grados), aplicando todas las decisiones de diseño acordadas.
- [ ] Crear HTML faltantes de Grado 9° (L1, L4, L5) y Grado 11° (L1, L2).
- [ ] Revisar el `PLAN_DE_AREA_GLOBAL_2027_v13.md` (asegurar coherencia con los HTML y la Ley 2626).
- [ ] Unificar `styles.css` (eliminar duplicados de `.btn-mini-doc` y agregar colores de 9° y 11°).
- [ ] Implementar las Líneas de Tiempo en la L6 (6°-10°).

## 4. ESTRUCTURA DE TRABAJO (CÓMO RETOMAR)
- **Saludo:** Iniciar con "Cordial saludo, José Vicente. Retomamos el proyecto..."
- **Contexto:** Adjuntar este archivo `CONTINUIDAD.md`.
- **Petición:** Indicar en qué lección nos quedamos y qué archivo toca corregir. 
  - Si es la L1: "Vamos a hacer la revisión de la Lección 1".
  - Si es la L2: "Vamos a insertar los datos STEAM en la L2".
  - Si es la L4: "Vamos a empezar la Lección 4".