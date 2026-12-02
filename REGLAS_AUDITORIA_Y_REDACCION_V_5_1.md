# REGLAS DE AUDITORÍA Y REDACCIÓN — Versión 5.0
## Rutas Multigrado de Tecnología e Informática
### I.E. Escuela Normal Superior Miguel de Cervantes Saavedra – Guacarí
**Prof. José Vicente Concha Escobar**
**Última actualización: Diciembre 2026**

---

## PRINCIPIOS RECTORES

1. **Autocontención**: Cada lección es un universo completo. El estudiante no necesita haber visto lecciones anteriores para comprender la actual.
2. **Correspondencia 1:1**: Cada HTML consume los 16 campos del JSON correspondiente.
3. **Accesibilidad**: Contenido legible por lectores de pantalla, con skip-links y botones de lectura en voz alta.
4. **Rigor conceptual**: Distinguir axioma de teorema, comprobar de demostrar, nivel matemático de nivel físico.
5. **Contextualización local**: Conectar con Guacarí, Valle del Cauca e industrias locales (ingenios azucareros, plantas avícolas).

---

## R-HTML: ESTRUCTURA HTML

### R-HTML-01: Correspondencia 1:1 JSON ↔ HTML
Cada HTML de grado debe consumir los 16 campos del JSON correspondiente, con correspondencia 1:1.

**Cumple:**
- El HTML de L1 P2 grado 11° consume los campos `PreguntaProblematizadoraPlanAula`, `DBA1PlanAula`, `EvidenciaAprendizaje1PlanAula`, etc.

**No cumple:**
- Un HTML que introduce contenido (ej. SOP/POS) no presente en ningún campo del JSON.

---

### R-HTML-02: Título coherente
El título del HTML debe coincidir con el campo `GradoPlanAula` del JSON.

**Cumple:**
- JSON: `"Undécimo (11°) — L1 P2: El límite de la fuerza bruta"`
- HTML: `<title>El límite de la fuerza bruta — Grado 11°</title>`

---

### R-HTML-03: Botones de lectura + script lector.js
El HTML debe cargar la hoja `../css/styles.css` y el script `../js/lector.js`. Los botones `#btn-leer` y `#btn-detener` deben existir al inicio del `<main>`.

**Cumple:**
```html
<div class="lector-controls">
  <button id="btn-leer">🔊 Escuchar</button>
  <button id="btn-detener" style="display: none;">⏹️ Detener</button>
</div>
<script src="../js/lector.js"></script>