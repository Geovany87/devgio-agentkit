# Precios: Puerto Rico y Estados Unidos continental

Verificado 2026-12-09. Etiquetas de confianza: V3 = tres o más fuentes independientes, V2 = dos, V1 = una, EST = estimación derivada aquí. Vuelve a comprobar las tarifas cada seis meses.

Original en inglés: [03-pricing-us-pr.md](../03-pricing-us-pr.md).

## Método de estimación
- **Tres puntos (PERT) por tarea**, en horas: E = (O + 4M + P) / 6, desviación estándar SD = (P - O) / 6. Rango del proyecto: suma de E más o menos 2 x sqrt(suma de SD^2) (unos 95% si las tareas son independientes). [V3]
- **COCOMO II** es para software grande, donde el tamaño en miles de líneas de código se puede estimar: PM = 2.94 x Tamaño^E x producto de los multiplicadores de esfuerzo, E = 0.91 + 0.01 x suma de los factores de escala (Boehm et al., COCOMO II Model Definition Manual, 2000). Úsalo como verificación cruzada en proyectos grandes, no en sitios web pequeños. [V3]
- Añade 10 a 20% para gestión de proyecto y comunicación; añade la contingencia para lo desconocido por separado y dilo.

## Qué dicen los datos oficiales de salarios
Las estadísticas de empleo y salarios ocupacionales (OEWS) de la BLS miden el **pago a empleados**, no las tarifas de facturación de freelancers, pero sirven de referencia para la diferencia entre mercados.

| Grupo (media por hora, mayo de 2024) | Área metro de San Juan | EE. UU. | Fuente |
|---|---|---|---|
| Todas las ocupaciones | $17.98 | $32.66 | [BLS San Juan](https://www.bls.gov/regions/northeast/news-release/occupationalemploymentandwages_sanjuan.htm) [V1 official] |
| Informática y matemáticas | $24.58 | $56.16 | la misma [V1 official] |
| Artes, diseño, entretenimiento, medios | $21.14 | $37.04 | la misma [V1 official] |

El pago a empleados en Puerto Rico en estos grupos es aproximadamente 45 a 55% del nivel de EE. UU. Busca una ocupación y un área metro específica (por ejemplo Filadelfia) en [data.bls.gov/oes](https://data.bls.gov/oes/).

## Rangos de precios de mercado (EE. UU., 2026)
Principalmente de encuestas de proveedores y agencias, que tienen un interés comercial. Úsalos como rangos aproximados y etiquétalos "mercado típico de EE. UU., 2026".

| Trabajo | Freelancer | Estudio o agencia | Confianza |
|---|---|---|---|
| Solo logo | $300 a $2,500 | $2,000 a $10,000+ | V3 freelance, V2 agency |
| Identidad de marca (logo, colores, tipografía, guías) | $1,000 a $6,000 | $4,000 a $20,000+ | V2 |
| Sitio web de pequeña empresa, 5 a 10 páginas | $1,500 a $5,000 | $5,000 a $15,000+ | V3 freelance, V2 agency |
| Plan de mantenimiento del sitio web | $80 a $300 al mes | | V1 |
| Soporte de TI gestionado | $100 a $250 por usuario al mes (rango amplio $50 a $300) | | V3 (una fuente en conflicto, más alta) |
| Por hora, desarrollo web | $20 a $150+ | $80 a $200+ | V1 |
| Por hora, diseño gráfico | $25 a $150 | $100 a $300+ | V1 |

## Niveles de tarifa para cotizar (el dueño fija las cifras finales)
Ninguna fuente publicada da tarifas de facturación de freelancers en Puerto Rico. Estos niveles son **EST**: el rango medio del mercado de EE. UU. escalado por la proporción salarial de la BLS, redondeado. Reemplázalos por las tarifas reales del dueño.

| Nivel | Puerto Rico local | EE. UU. continental (incl. Filadelfia) |
|---|---|---|
| Junior o trabajo de producción simple | $30 a $50/h | $50 a $85/h |
| Trabajo profesional estándar | $50 a $85/h | $85 a $135/h |
| Senior, especialista, urgente | $85 a $125/h | $135 a $200/h |

## Estructura de la cotización
1. Alcance: entregables, exclusiones, supuestos, responsabilidades del cliente, número de rondas de revisión.
2. Tabla de estimación por tarea (O, M, P, E, SD).
3. Tres opciones:
   - **Esencial:** lo mínimo que resuelve el problema.
   - **Recomendada:** lo que harías para tu propio negocio.
   - **Integral:** añade elementos de crecimiento (configuración de SEO, plan de mantenimiento, recursos extra).
4. Costos de paso (pass-through) listados por separado con quién paga y si se repiten: dominio, hosting, correo, licencias de SaaS, recursos de stock, fuentes, impresión.
5. Pago: 50% al empezar, 30% en un hito intermedio, 20% a la entrega, salvo que el dueño indique otra cosa. La propiedad intelectual se transfiere con el pago final (ver referencia 02).
6. Fecha de validez (por ejemplo 30 días) y el nivel de tarifa usado.

## Impuestos (señalar, no calcular como hecho legal)
No es asesoría legal; revísalo con un abogado o CPA con licencia en PR/EE. UU.
- IVU de Puerto Rico: tasa general 11.5%; servicios entre empresas y servicios profesionales designados a una tasa reducida de 4% [V3 for 4%]. Qué servicios califican requiere verificación con Hacienda.
- Pensilvania: 6% de impuesto estatal sobre ventas; muchos servicios profesionales no son gravables, y algunos productos digitales sí. Consulta el Departamento de Ingresos de PA y las reglas de Filadelfia para el servicio específico.
