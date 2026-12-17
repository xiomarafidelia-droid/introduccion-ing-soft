# Resumen: Modelado de Requisitos (Introducción a la Ingeniería de Software)

**Institución:** Universidad Autónoma del Perú  
**Curso:** Introducción a la Ingeniería de Software  
**Sesión:** Modelado de Requisitos  

## 🎯 Resultado de aprendizaje
Al finalizar la sesión, el estudiante diseña un **diagrama de casos de uso** para un sistema simple, identificando **actores** y **funcionalidades** con precisión en las relaciones.

---

## 1. Introducción al Modelado de Requisitos
Es una etapa fundamental del ciclo de vida del software cuyo objetivo es **identificar, analizar y validar** las necesidades de los usuarios y las funciones que debe ofrecer el sistema.

### ¿Por qué es importante?
- **Reduce ambigüedades** y malentendidos durante el desarrollo.
- **Facilita la comunicación** entre los *stakeholders* (interesados) y el equipo técnico.
- **Define el alcance** real del proyecto.
- **Sirve de base** para la arquitectura, el diseño y las pruebas.
- *Referencia (Sommerville):* la ingeniería de requisitos *"define el fundamento para el desarrollo de sistemas exitosos"*.

---

## 2. Introducción a UML (*Unified Modeling Language*)
UML es un **lenguaje estándar y visual** para modelar sistemas orientados a objetos, permitiendo representar requisitos, estructura y comportamiento.

- **Características clave:** visual, flexible, extensible, abarca aspectos estructurales y comportamentales, y mejora la documentación.
- **Ventajas:** lenguaje universal entre equipos, optimiza el análisis y sirve de plano base para diseño y desarrollo.

### Tipos de diagramas UML
1. **Diagramas Estructurales (parte estática):** representan elementos que no cambian durante la ejecución (clases, objetos, componentes, arquitectura).
2. **Diagramas de Comportamiento (parte dinámica):** modelan cómo actúa el sistema durante la ejecución (flujos de interacción, acciones, eventos, cambios de estado).

---

## 3. Diagrama de Clases
Herramienta esencial en Programación Orientada a Objetos (POO) para representar la **estructura estática** del sistema: clases, atributos, operaciones y vínculos. (Se relaciona conceptualmente con el diagrama Entidad–Relación E/R para modelar datos).

### Niveles de visibilidad (acceso)
- **`+` Pública:** accesible desde cualquier parte de la aplicación.
- **`-` Privada:** solo utilizable dentro de la misma clase donde se declara.
- **`#` Protegida:** utilizable dentro de la clase original y sus subclases (herencia).

### Relaciones y multiplicidad
- **Multiplicidad:** indica cuántos elementos participan en una relación (ej. `1`, `n`, `*`, o un rango).
- **Nombre de asociación:** verbo que describe la acción (ej. *«Una empresa contrata a n empleados»*).
- **Tipos de relaciones:**
  - **Asociación** (línea continua): vínculo general entre clases (ej. *Persona — Mascota*).
  - **Dependencia** (flecha punteada): una clase usa temporalmente a otra (ej. *GestorPagos ---> PasarelaPagos*).
  - **Composición** (rombo negro relleno): relación fuerte todo–parte donde la parte depende del todo (ej. *Vuelo ♦— Pasajero*).
  - **Agregación** (rombo blanco vacío): relación todo–parte más débil (ej. *Mesa ◇— Tabla de madera*).
  - **Herencia** (flecha con triángulo vacío): especialización de una clase padre (ej. *Pez, Perro, Gato —▷ Animal*).

### Buenas prácticas en diagramas de clases
- Dividir diagramas extensos en diagramas más pequeños y vinculados.
- Evitar cruces innecesarios de líneas.
- Usar colores para agrupar módulos y mejorar la legibilidad.

### Ejemplo del curso: *Gestión de Matrículas Universitarias*
- **Clases:** `Estudiante`, `Curso`, `Matrícula`, `Docente`, `Pago` (con sus atributos y métodos como `realizarMatricula()`, `registrarNotas()`, `procesarPago()`).

---

## 4. Diagrama de Casos de Uso
Representa las interacciones entre los **actores externos** y el **sistema**, mostrando *qué puede hacer* el usuario con el sistema.

### Componentes principales
- **Actores:** personas o sistemas externos que interactúan con el sistema.
- **Casos de uso (óvalos):** funcionalidades que el sistema ofrece.
- **Límites del sistema (rectángulo):** define qué forma parte del sistema modelado.
- **Relaciones:** asociación de comunicaciones, generalización, **inclusión (`<<include>>`)** y **extensión (`<<extend>>`)**.

### Ejemplo del curso: *Gestión de Matrículas Universitarias*
- **Actores:** `Estudiante`, `Administrador`, `Docente`.
- **Casos de uso:** *Registrarse en el sistema*, *Iniciar sesión*, *Consultar cursos disponibles*, *Realizar matrícula*, *Pagar matrícula*, *Generar reporte de matrícula*, *Registrar notas*, *Actualizar información del estudiante*.

### Buenas prácticas y creatividad en flujos
- Diseñar flujos claros y simplificados, contemplando excepciones y escenarios alternos.
- Dividir casos de uso extensos y usar `<<include>>` o `<<extend>>` para evitar duplicidad.
- Representar integraciones con sistemas externos y actores secundarios.

---

## 5. Puntos Clave y Metacognición
- **Idea central:** modelar requisitos con precisión garantiza que el software responda a las necesidades reales del usuario y reduce errores costosos en el desarrollo.
- **Preguntas de metacognición:** ¿Qué nuevas perspectivas desarrollaste? ¿Cómo explicarías los conceptos clave brevemente? ¿Qué parte aplicarías primero en un proyecto real?

## 6. Referencias principales
1. OMG — *UML Specification v2.5.1* (2017)
2. I. Sommerville — *Software Engineering*, 10.ª ed. (2016)
3. R. Pressman & B. Maxim — *Software Engineering*, 9.ª ed. (2020)
4. A. Dennis et al. — *Systems Analysis and Design*, 8.ª ed. (2021)
5. IEEE — *ISO/IEC/IEEE 29148:2018 Requirements Engineering* (2018)
6. K. Fowler — *UML Distilled*, 4.ª ed. (2018)
