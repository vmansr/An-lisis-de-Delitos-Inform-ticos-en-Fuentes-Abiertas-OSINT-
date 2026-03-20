# Análisis de Delitos Informáticos y Huella Digital (OSINT) 🕵️‍♂️💻

Este proyecto presenta un estudio detallado sobre la **exposición de datos personales en fuentes abiertas** y el análisis de riesgos desde la perspectiva de un atacante El trabajo fue realizado para la asignatura de **Seguridad en los Sistemas de Información** en la **UNIR**.

## 📌 Objetivos del Proyecto
* **Auditoría OSINT**: Evaluar la huella digital propia mediante técnicas de recolección de información pública.
* **Modelado de Amenazas**: Identificar vectores de ataque basados en la información recolectada (Phishing, Suplantación, Fuerza Bruta).
* **Mitigación de Riesgos**: Definir procedimientos técnicos y legales para reducir la superficie de exposición.

## 🛠️ Metodología de Búsqueda
Se aplicaron técnicas avanzadas de recolección de datos en diversas capas de la web:
* **Motores de Búsqueda**: Uso de *Google Dorks* (`allintext:`, `site:gov.co`, `filetype:pdf`) para localizar expedientes judiciales y resoluciones administrativas.
* **Fuentes Gubernamentales**: Consulta en bases de datos de la **Rama Judicial** y el **ICA** (Colombia) para identificar procesos de cobro y sanciones.
* **Redes Profesionales/Sociales**: Análisis de metadatos y visibilidad en plataformas como LinkedIn y Facebook.

## ⚠️ Análisis de Riesgos (Perspectiva del Atacante)
El informe analiza cómo la "especificidad" de los datos permite ataques de alta efectividad:
* **Ingeniería Social Dirigida**: Uso de deudas reales o procesos judiciales vigentes como "puntos de enganche" en correos fraudulentos.
* **Suplantación de Identidad**: Aprovechamiento de números de cédula expuestos en documentos PDF indexados para trámites administrativos.
* **Dificultad de Obtención**: Calificada como **Baja**, debido a que la información jurídica en Colombia es pública y fácilmente indexable.

## 🛡️ Medidas de Prevención y Autoprotección
Se proponen estrategias basadas en el modelo **Zero Trust** (Duda por sistema):
1.  **Habeas Data (Derecho al Olvido)**: Ejercer el derecho legal para que entidades retiren documentos públicos una vez cumplida su finalidad.
2.  **Seguridad Técnica**: Implementación obligatoria de **2FA** mediante aplicaciones (Google/Microsoft Authenticator) para detener ataques de fuerza bruta.
3.  **Vigilancia Activa**: Configuración de **Google Alerts** para monitorear nuevas indexaciones del nombre completo en tiempo real.
4.  [cite_start]**Opacidad de Datos**: Evitar la publicación de fotos con uniformes o carnets que revelen ubicaciones exactas.

## 🛠️ Stack Tecnológico y Herramientas (Enfoque de Ingeniería)
Como parte del proceso de automatización y análisis de datos, se sugiere el uso de las siguientes herramientas y librerías de Python:

* **Google Search Python SDK**: Para la automatización de *Dorks* y extracción masiva de URLs.
* **Pandas**: Utilizada para la estructuración y limpieza de la base de datos de hallazgos (Nombre, Fuente, Tipo de Dato, Sensibilidad).
* **Matplotlib / Seaborn**: Para la visualización de la superficie de ataque y categorización de riesgos (Bajo, Medio, Alto).
* **PyPDF2 / PDFMiner**: Para el análisis de metadatos en los archivos PDF encontrados en sitios gubernamentales (`.gov.co`), permitiendo identificar fechas de creación y autores originales.

### Ejemplo de Estructura de Datos (Análisis de Sensibilidad)
| Fuente | Tipo de Dato | Sensibilidad | Impacto Potencial |
| :--- | :--- | :--- | :--- |
| Rama Judicial | Jurídico / Cédula | ALTA | Phishing dirigido / Embargos falsos |
| ICA | Sancionatorio | MEDIA | Suplantación administrativa |
| Redes Sociales | Profesional / Personal | MEDIA | Ingeniería Social |

---

## 🚀 Próximos Pasos (Implementación)
* [ ] Script en Python para monitoreo automático de menciones (vía RSS/Alerts).
* [ ] Dashboard de visualización de riesgos personales basado en la huella digital.
* [ ] Guía técnica para el ejercicio del "Derecho al Olvido" automatizado.

---

## 📝 Conclusión Principal
> "La seguridad digital es como lavarse los dientes; es un hábito diario de cuidar lo que compartimos."
Este ejercicio demuestra que la primera línea de defensa es el criterio propio y la capacidad de cerrar las puertas que la tecnología deja abiertas involuntariamente.

---
**Autor:** Víctor Manuel Sánchez Ramírez  
**Año:** 2026   
**Institución:** Fundación Universitaria Internacional de la Rioja (UNIR) 

---

¿Te gustaría que incluya también una sección de "Instalación" o "Uso" por si planeas subir algún script de Python que automatice estas búsquedas con Google Dorks?
