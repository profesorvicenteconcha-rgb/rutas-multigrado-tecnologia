# Protocolo de Curaduría, Consonancia y Redacción: Audio-Guías y Lecciones HTML (v1.0)

Este documento establece las reglas estándar para auditar, afinar y alinear el contenido de las audio-guías (*podcasts*) con las lecciones web en HTML, garantizando rigor técnico, integridad visual y pertinencia contextual para la audiencia.

---

## 1. Principios Rectores

1. **Fidelidad Audio–Texto:** Ningún ítem listado en la tarjeta del *podcast* puede prometer contenidos que no se aborden de forma efectiva en la grabación.
2. **Integridad de Plantilla y Estilos:** La estructura HTML, clases CSS, estilos en línea y rutas de recursos se mantienen intactos para preservar la identidad visual de cada grado.
3. **Consonancia Pedagógica:** Los casos o ejemplos clave narrados en el audio deben encontrar eco en el texto de la lección mediante una secuencia causal clara y una pregunta reflexiva.
4. **Arraigo Territorial (Contextualización):** Cuando un ejemplo lo permita, se adapta a escenarios reconocibles del entorno de los estudiantes sin perder rigor técnico ni caer en dramatismos.
5. **Edición Quirúrgica:** Se interviene exclusivamente el bloque o archivo solicitado, evitando modificaciones no pedidas en el resto del documento.

---

## 2. Reglas Operativas

### Regla 1: Auditoría y ajuste de la tarjeta del *Podcast*
* **Verificación de pertinencia:** Contrastar cada viñeta de la tarjeta con el guion o audio real. Si un punto no aparece o solo se menciona de manera tangencial, se sustituye por un tema central que sí se desarrolle en el episodio.
* **Precisión de la entradilla:** La frase introductoria debe sintetizar el alcance real del episodio, evitando atribuir un fenómeno complejo a una sola causa si el audio explica varios mecanismos.
* **Rigor terminológico:** Cada ítem debe reflejar con exactitud los conceptos técnicos explicados en la grabación (por ejemplo, diferenciar entre estado flotante, limpieza de señal, verificación formal y fabricación).

### Regla 2: Preservación estricta del HTML y los estilos
* **Prohibición de alterar estilos:** No modificar atributos `style`, clases (`class`), etiquetas contenedoras, reproductores `<audio>` ni enlaces de descarga.
* **Sustitución limpia:** Cambiar únicamente el contenido textual dentro de las etiquetas correspondientes (`<p>`, `<span>`, `<strong>`, etc.).

### Regla 3: Articulación de ejemplos entre Audio y Lección
* **Ubicación estratégica:** Integrar los ejemplos narrados en el *podcast* dentro de la sección de aplicación o conexión real de la lección (por ejemplo, *Conexión con la IA* o *Cierre metacognitivo*).
* **Estructura causal de 4 pasos:**
  1. *Escenario y condición crítica:* Presentar la situación y la variable límite (velocidad, tiempo de respuesta, interferencia).
  2. *Fallo lógico o físico:* Explicar qué sucede si la señal pierde certeza o queda ambigua.
  3. *Consecuencia en el sistema:* Describir el impacto concreto en la toma de decisiones del dispositivo.
  4. *Pregunta de transferencia:* Cerrar con un interrogante que obligue al estudiante a razonar sobre el paso de la certeza lógica al riesgo real.

### Regla 4: Personalización geográfica y cultural de la audiencia
* **Anclaje local:** Situar los ejemplos aplicados en corredores, espacios o dinámicas cercanas a la institución y su región (por ejemplo, vías del Valle del Cauca y entornos próximos a Guacarí) cuando esto facilite la comprensión.
* **Criterio ético y pedagógico:** Usar situaciones cotidianas verosímiles (como exceder el límite de velocidad en un tramo recto de alto flujo) con enfoque preventivo y científico, evitando el sensacionalismo.

### Regla 5: Alcance y entrega de modificaciones
* **Delimitación previa:** Confirmar si la entrega requiere únicamente el fragmento HTML específico (como `<section class="podcast-section ...">`), una tarjeta puntual o el archivo completo.

---

## 3. Lista de Chequeo Rápida (Checklist por Lección)

- [ ] **Contraste con el audio:** ¿Todos los ítems de la tarjeta del *podcast* se explican realmente en la grabación?
- [ ] **Entradilla precisa:** ¿El párrafo inicial resume fielmente el enfoque completo del episodio?
- [ ] **Estilos intactos:** ¿Se conservaron sin cambios las clases, estilos en línea, iconos y enlaces?
- [ ] **Puente con la lección:** ¿El ejemplo central del audio está conectado con una sección de análisis y su pregunta guía en el HTML?
- [ ] **Pertinencia local (si aplica):** ¿El caso aplicado resulta cercano y comprensible para el contexto de los estudiantes?
- [ ] **Alcance respetado:** ¿Se entregó únicamente el fragmento o archivo solicitado?

---

## 4. Flujo de Trabajo Recomendado (4 Pasos)

1. **Auditar:** Escuchar el episodio y marcar los puntos de la tarjeta que no coinciden o requieren precisión técnica.
2. **Afinar el bloque del *podcast*:** Actualizar solo los textos dentro de la estructura HTML original.
3. **Conectar en la lección:** Redactar o ajustar el caso práctico en la sección de aplicación, incorporando el contexto territorial si aporta claridad.
4. **Verificar:** Revisar el código resultante con el *checklist* antes de publicar o integrar en el portal educativo.