# Resumen — Sesión: Ciclo de Vida del Desarrollo de Software

**Curso:** Introducción a la Ingeniería de Software (Universidad Autónoma del Perú)  
**Resultado de aprendizaje de la sesión:** Comparar los modelos de ciclo de vida del software mediante un cuadro comparativo, analizando sus fases y aplicabilidad.

---

## 1. ¿Qué es el Ciclo de Vida del Software?
Es el conjunto de etapas y procedimientos organizados que guían el desarrollo, operación, mantenimiento y evolución de un sistema desde su creación hasta su retiro [1]–[4], permitiendo planificar tareas y transformar necesidades del usuario en productos funcionales y mantenibles.

### Las 6 Fases (IEEE Std 12207-2017 [2])
1. **Análisis de requisitos:** comprender qué necesita el usuario (**funcional:** *qué debe hacer*; **no funcional:** *cómo debe comportarse*). Previene reprocesos y sobrecostos.
2. **Diseño del sistema (arquitectura y diseño):** define *cómo lo va a hacer* (arquitectura robusta, escalable, estándares, reducción de riesgos técnicos y calidad futura).
3. **Desarrollo / Codificación:** convierte el diseño en código ejecutable siguiendo arquitectura, estándares y pruebas continuas (fase crítica).
4. **Implementación / Despliegue:** prepara, configura e instala el sistema en producción de forma controlada, minimizando riesgos y automatizando despliegue y *rollback*.
5. **Pruebas (testing):** verifica requisitos funcionales y no funcionales antes de pasar a producción, asegurando calidad, rendimiento, seguridad y usabilidad.
6. **Mantenimiento:** correcciones, mejoras, adaptación a nuevos entornos y nuevas funciones tras el despliegue. Es la fase más larga y costosa.

---

## 2. Modelos Clásicos del Ciclo de Vida
- **Cascada:** etapas lineales secuenciales; fácil y bien documentado, pero rígido ante cambios. Ideal para proyectos pequeños con requisitos estables.
- **Modelo en V:** alinea cada fase de desarrollo con una de pruebas; alta trazabilidad y calidad, pero costoso cambiar. Ideal para sistemas embebidos o críticos (salud, aeronáutica).
- **Prototipos:** crea un prototipo temporal para validar ideas y aclarar requisitos; reduce incertidumbre, aunque puede generar falsas expectativas.
- **Incremental:** entrega versiones funcionales cada vez más completas; reduce riesgos con entregas tempranas; requiere buena planificación.
- **Espiral (Boehm):** ciclos de planificación → análisis de riesgos → desarrollo → evaluación; muy flexible para proyectos grandes y riesgosos, aunque complejo y costoso.
- **RAD (Desarrollo Rápido de Aplicaciones):** prototipado rápido + alta participación del cliente; muy veloz, pero no apto para proyectos grandes.

---

## 3. Modelos Modernos del Ciclo de Vida
- **Ágil (Agile):** iterativo, entregas rápidas y *feedback* constante; flexible, pero requiere disciplina.
- **Scrum:** *sprints* de 1–4 semanas con roles definidos (PO, SM, equipo); ideal para equipos pequeños y medianos.
- **Kanban:** flujo continuo con tablero visual; fácil adopción, útil en soporte TI y mantenimiento.
- **XP (Extreme Programming):** pruebas intensivas, programación en parejas y CI/CD; alta calidad de código, exige alta disciplina.
- **DevOps:** integra desarrollo + operaciones mediante automatización y CI/CD; despliegues rápidos y calidad continua en grandes empresas y microservicios.
- **Lean Software Development:** minimiza desperdicio, entrega rápido y mejora continuamente.
- **Basado en componentes:** reutiliza componentes/módulos existentes para ahorrar tiempo y estandarizar.
- **Híbrido:** combina planeación tradicional con ejecución ágil; útil al migrar desde cascada.

---

## 4. Puntos Clave y Referencias
- Organizar el desarrollo en 6 fases garantiza calidad y menor riesgo; los modelos clásicos y modernos se eligen según el tipo de proyecto, incertidumbre y necesidad de flexibilidad o control.
- **Referencias:** [1] Sommerville (2016), [2] IEEE Std 12207-2017, [3] Pressman & Maxim (2020), [4] Schach (2011).
