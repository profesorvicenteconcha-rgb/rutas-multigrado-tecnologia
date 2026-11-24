# CONTINUIDAD DEL PROYECTO: RUTAS MULTIGRADO TECNOLOGÍA E INFORMÁTICA

Este documento es el "cerebro" del proyecto. Contiene la auditoría, las decisiones de diseño y el plan de acción para el Periodo 2. Úsalo al iniciar nuevas conversaciones para no perder el contexto.

## 1. CONTEXTO GENERAL
- **Institución:** I.E. Escuela Normal Superior Miguel de Cervantes Saavedra (Guacarí, Valle).
- **Docente:** José Vicente Concha Escobar.
- **Periodo:** Periodo 2 — Año escolar 2027.
- **Estructura del Repositorio:** `rutas-multigrado-tecnologia` (local y GitHub Pages).
- **Características:**
  - 6 lecciones para grados 6° a 10°.
  - 3 lecciones para grado 11° (cada una de 3 semanas).
  - Metodología de Aula Invertida (1 hora semanal en 10° y 11°; 2 horas en 6° a 9°).
  - Enfoque transversal: IA (Inteligencia Artificial).
  - Normativa: Ley 2626 de 2026 (a incluir en el Plan de Área y HTML).

## 2. AUDITORÍA Y DECISIONES TOMADAS
- **Duplicidad 9° vs. 10°:** Se detectó que las L3 y L5 de 9° y 10° eran idénticas. *Decisión:* 9° se enfocará en análisis teórico y montaje físico; 10° profundizará en simulación y diseño (EasyEDA).
- **Duplicidad 6° y 7°:** En L3 y L4 las preguntas eran idénticas. *Decisión:* 6° se enfocará en descubrimiento y analogía (juegos, cuerpo humano); 7° en aplicación y lógica positiva/negativa.
- **Calendario (Semanas):** Se unificará la numeración. Para 6°-10°: L1(1-2), L2(3-4), L3(5-6), L4(7-8), L5(9-10), L6(11-12). Para 11°: L1(1-3), L2(4-6), L3(7-9).
- **Grado 11°:** No tiene L4, L5 ni L6. En su lugar, la L3 se extiende 3 semanas y culmina con una **Línea de Tiempo de Repaso**.
- **Grado 9°:** Tiene 6 lecciones (JSON), pero faltan HTML en varias lecciones (L1, L3, L4, L5).
- **UX (L6 y Grado 11°):** Se implementará una **"Línea de Tiempo de Repaso"** al final del periodo (en la L6 para 6°-10° y en la L3 para 11°), reemplazando el esquema de "Cuatro Miradas" por un repaso cronológico de todo lo visto en el periodo.

## 3. PLAN DE ACCIÓN (FASE DE CORRECCIÓN DE HTML)
Vamos a corregir los archivos uno por uno (Opción A), empezando por la Lección 1.

### Frente 1: Estandarización Técnica (Aplicar a TODOS los HTML)
- [ ] Cambiar `<div class="container">` por `<main class="container" id="contenido-principal">`.
- [ ] Insertar `<a href="#contenido-principal" class="skip-link">Saltar al contenido</a>` después de `<body>`.
- [ ] Agregar los botones de lectura (`btn-leer`, `btn-detener`) en la `top-nav-bar`.
- [ ] Insertar `<script src="../js/lector.js"></script>` antes de cerrar `</main>`.
- [ ] Unificar el pie de página y añadir referencia a la Ley 2626 de 2026.

### Frente 2: Creación de HTML Faltantes (Según corresponda)
- [ ] Crear HTML de Grado 9° (L1, L3, L4, L5).
- [ ] Crear HTML de Grado 11° (L1, L2, L3).
- [ ] Crear HTML de Grado 6° (L6).

### Frente 3: Corrección de Errores Puntuales
- [ ] **CSS:** Eliminar bloque duplicado de `.btn-mini-doc` y agregar colores para 9° y 11°.
- [ ] **Grado 6° (L3):** Corregir redacción duplicada en taller del detective.
- [ ] **Grado 8° (L3):** Corregir etiqueta `<li>` rota en taller del multímetro.
- [ ] **Grado 7° (L5):** Eliminar el carácter `<` suelto.
- [ ] **Grado 6° (L6):** Reparar HTML roto (divs de más) entre Card 2 y Card 3.

### Frente 4: Cierre de Periodo (Línea de Tiempo)
- [ ] Diseñar la "Línea de Tiempo de Repaso" para L6 (6° a 10°) y L3 (11°).

## 4. ESTADO ACTUAL DEL TRABAJO
- **Siguiente paso:** Corregir los HTML de la **Lección 1** (Grados 6° a 11°), aplicando el Frente 1 y 3.
- **Entregables:** En el próximo mensaje, el asistente entregará el código HTML corregido de la Lección 1.