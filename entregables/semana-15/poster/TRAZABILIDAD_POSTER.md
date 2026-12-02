# Trazabilidad del póster «Anemia Junín» (A1)

Cada cifra o afirmación del póster (`poster-anemia-junin.html`) con la sección o tabla de `entregables/semana-15/Informe_Unidad_IV_Anemia_Junin.md` de la que sale. Resincronizado con el informe final (revisión del 02/12/2026): las Tablas 1 a 44 conservan su número; desde la 45 la numeración cambió (3.4.3.1 añadió las Tablas 45 a 48 y la ingeniería inversa, hoy sección 3.4.3.2, las Tablas 49 a 54 y la Figura 133). Las referencias [n] del póster siguen el orden de aparición y no coinciden con la numeración del informe; la correspondencia está al final.

| Cifra o afirmación del póster | Sección / tabla del informe (o archivo) |
| --- | --- |
| Prevalencia de anemia 39,0 % en niñas y niños de 6 a 35 meses en Junín (ENDES 2025) [1] | 1.1, «Contexto y evolución del proyecto» (referencia [8] del informe) |
| Extracto DIRESA Junín: 12 486 diagnósticos (HIS) [2] | 1.2, párrafo inicial y Tabla 4 (referencia [10] del informe) |
| 53,7 % sin dosaje de cierre a 6 meses | 1.2, Tabla 4 (6 703/12 486) |
| 17,9 % sin ningún dosaje de control | 1.2, Tabla 4 (2 237/12 486) |
| 29,5 % con los tres controles | 1.2, Tabla 4 (3 682/12 486) |
| Dosaje a 1, 3 y 6 meses: 67,1 %, 54,7 %, 46,3 % (Fig. 1) | 1.2, Tabla 4 y Figura 1 del informe |
| Westgard et al.: herramienta mHealth, visitas domiciliarias, protocolo de ensayo sin conclusiones de eficacia [3] | 1.1, antecedente 7 |
| El sistema vigila controles y clasifica la hemoglobina con reglas referenciales; no diagnostica ni prescribe | 1.2, «Alcance y límites» |
| Sin piloto en posta; datos sintéticos o seudonimizados; WhatsApp simulado | 1.2, «Alcance y límites»; Tabla 7 (modo SIMULADO) |
| Objetivo general (mejora continua del proceso de software) | 1.3, objetivo general de la asignatura |
| Seis brechas B1 a B6 con línea base | 1.2 y Tabla 8 |
| Diagrama C4 de contenedores (Fig. 2) | `.claude/diagramas/png/53_s6_c4_contenedores_fastapi.png` (diagrama de S6, Incremento 1) |
| Python 3.11, FastAPI, SQLAlchemy, PWA | 1.1 «Contexto» (FastAPI, PWA); 3.4.3 y 3.4.3.1 (Python 3.11, `actions/setup-python`); Tabla 17 (SQLAlchemy, PWA en `web/`) |
| SQLite, PostgreSQL, Supabase | 1.1 «Contexto» (SQLite local, PostgreSQL Supabase); Tabla 10 (PostgreSQL 16 en el CI) |
| UML, C4, hexagonal, OpenAPI | 2.4, 3.2.3 (Tabla 17), Tabla 16 (contrato OpenAPI) |
| Docker, Render, GitHub Actions | 3.2.2 (Tabla 15); 3.4.3.1 (Tablas 45 a 48) |
| pytest, Playwright, Ruff | 3.2.2 (Tablas 14 y 15), Tabla 16; 3.4.3.1 (Tabla 46 y lista de pasos de `calidad-y-pruebas`) |
| Scrum + DevOps, GitFlow, SemVer; mejora de procesos según Sommerville [5] | 3.1.3 (modelo seleccionado), 2.6, 2.1 (referencia [12] del informe) |
| Asistente de IA (Claude) bajo supervisión del equipo | Portada del informe, integrantes y Tabla 1 (fila «Apoyo») |
| Tabla por unidades I a IV (trabajo y método) | 1.3 (objetivos por unidad) y sección 3 (3.1 a 3.4); `.claude/contexto/SILABO_RESUMEN.md` (unidades) |
| Brechas B1 a B4 = 1,0; B5 = 0,0; B6 = 0,5; M3.1 = 4,5/6 = 75,0 % (Fig. 3) | 3.1.2, Tabla 8 |
| Modelo híbrido 4,75; Kanban + DevOps + DataOps 3,85; Incremental + Espiral 2,95 (Fig. 4) | 3.1.3, Tabla 11 |
| Tailoring [6] (Heeager y Nielsen) | 1.1, antecedente 2 (referencia [2] del informe) |
| 6 incrementos, 133 puntos de historia (SP); 4 entregados (76 SP, 57,1 %) | 3.1.4, Tabla 12 |
| Desviaciones +2, +5, +4 y −10 días | 3.1.4, Tabla 13 |
| INC-5 e INC-6 no construidos | 3.1.4, Tabla 12 |
| Pruebas 73 / 328 / 499 / 660, E2E 4 / 15 / 24 / 28, cobertura 99 % / 100 % / 99,70 % / 99,79 % | 3.2.4, Tabla 21 |
| 0 importaciones de terceros en el dominio | 3.2.2 Tabla 16 (criterio 2) y 3.2.3 Tabla 18 |
| 25 pruebas de arquitectura | 3.2.2 Tabla 16; 3.2.3 Figura 12 |
| 19/19 escenarios con capturas | 3.2.2 Tabla 16 (criterio 5) |
| 29 rutas en el contrato OpenAPI | 3.2.2 Tabla 16 (criterio 4) y Tabla 14 |
| Competencias del sílabo: Gestión de proyectos (transversal) y Uso de herramientas modernas (específica) | `.claude/contexto/SILABO_RESUMEN.md`, sección 1 |
| Evidencia de la competencia Gestión de proyectos: WBS, 133 SP, hitos H0 a H7, desviaciones, 19 acciones de mejora | 3.1.4 (WBS, Tablas 12 y 13), 3.3.4 (Tabla 41, 19 acciones) |
| Evidencia de la competencia Herramientas modernas: Git, GitHub Actions, pytest, Playwright, Docker, Render, Supabase | 3.2.2 (Tabla 15), 3.4.2 y 3.4.3.1 (Tablas 45 a 48) |
| Índice FURPS+ por factor: F 100; U 82,7 / 72,4; R 84,0 / 72,0; P 85,0 / 68,0; S 99,0 / 99,0; + 66,8 / 44,5; IC 87,67 % y 78,43 % (Fig. 5) | 3.3.2.1, Tabla 29 |
| Niveles CMMI-DEV: ESTIM 1, PLAN 2, PQA 1, CM 2, VER 2, VAL 1, CAR 1 (Fig. 6) | 3.3.3, Tabla 36 |
| OWASP Top 10:2025: 1 categoría mitigada, 7 parciales, 2 no mitigadas | 3.3.2.4, párrafo «Resumen» tras la Tabla 33 |
| p95 de 1 100 ms con 50 usuarios, no cumple la meta de 800 ms | 3.3.2.3, Tabla 32 (fila v4.0-Inc4); 3.1.2 Tabla 9 |
| GQM: 3 metas y 6 métricas medidas con scripts en los cuatro incrementos | 2.5 (Tabla 6) y 3.3.1 (Tabla 22) |
| Plan de mejora CAR: 19 acciones; 1 cumplida y ninguna con efecto medido al 30/10/2026 | 3.3.3 Tabla 36 (fila CAR); 3.3.4 Tabla 41 |
| Cadena RFC → Issue → Rama → PR → Tag → Release | 3.4.4, Tabla 55 (antes Tabla 45); 1.3 Tabla 5 (objetivo 5) |
| 6 releases hasta v4.0.1 | 3.4.2, Tabla 44 |
| 7 RFC (#14 a #20); 6/6 evaluadas por el CCB | 3.4.1 Tabla 42; 3.4.4 Tabla 56 (RFC evaluadas 6/6; la #16 es un duplicado) |
| 12 dominios PDCA, 10 verificados | 3.4.4, Tabla 57 (dominios 10 y 11 «En proceso») |
| 9/9 integraciones en main por PR | 3.4.4, Tabla 56 |
| Integraciones por PR 47 % a 100 %; commits convencionales 22 % a 87,5 % (Fig. 7) | 3.4.4, Tabla 56 (columnas «Antes del 06/11» y «Al 16/11 (con T-026)») |
| Ruleset `ownermerge` activo en `main` y `develop`; revisión de par en las PR #36 y #37 | 3.4.1 (reglas de protección y «Revisión de código por pares»); Tabla 56 y Tabla 57 (dominios 4 y 5) |
| CI en GitHub Actions; 7/7 ejecuciones en `main` con calidad en verde [7] | 3.4.3.1 (Tablas 45 y 46) y Tabla 56 (fila «Ejecuciones de CI en `main`», Figura 129) |
| Ingeniería inversa: 90 archivos, 6 528 líneas de código, 204 clases, 500 funciones y métodos | 3.4.3.2, Tabla 50 (fila Total, 204 clases y 500 funciones también en Tablas 49 y 51); `ingenieria_inversa/metricas.json` (`archivos`, `totales.codigo`, `totales.clases`, `funciones_y_metodos`) |
| Ingeniería inversa: 12 paquetes | 3.4.3.2, Tabla 49 («Grafo de 12 paquetes») y Figura 133; `ingenieria_inversa/metricas.json`, clave `paquetes` |
| Complejidad ciclomática media 3,03 y máxima 17; 0 violaciones de la regla hexagonal | 3.4.3.2: Tabla 50 (3,03 / 17), párrafo «Hallazgos» (3,03) y párrafo de verificación (cuatro reglas, 0 violaciones); Tabla 54 y «Lectura de la regla hexagonal»; `metricas.json` |
| 7 archivos de salida (JSON, 4 CSV, DOT, SVG) | 3.4.3.2, Tabla 49 (reportes generados: JSON, 4 CSV, DOT y SVG) |
| Discusión, Westgard (protocolo sin resultados de eficacia, PWA con datos sintéticos) | 1.1 antecedente 7; 1.2 «Alcance y límites» |
| Discusión, Nunkesser: hexagonal para lógica de negocio no trivial; 0 importaciones de terceros | 1.1 antecedente 1; 3.2.3 Tabla 18 |
| Discusión, Heeager y Nielsen: caso farmacéutico regulado; Product Owner simulado | 1.1 antecedente 2; 3.2.1 (aprobación del Product Owner simulada) |
| Discusión, Santos et al.: 90 proyectos de GitHub; aquí uno con 7/7 ejecuciones verdes | 1.1 antecedente 6; 3.4.4 Tabla 56 |
| Cómo continuar: piloto con SUS y validación; Incremento 5 (RFC #20); seguridad (RFC #18 y #19); sin bypass, GHCR y pre-commit | 5 (recomendaciones 1, 2, 4, 5, 6); 3.4.1 Tabla 42 (RFC #18, #19 y #20) |
| Capturas Fig. 9 (Inc. 1, Inc. 3, Inc. 4) | Capturas reales de `entregables/semana-10/evidencias/software/` (ver abajo) |
| Conclusión: PMV y cuatro incrementos, 660 pruebas, 28 E2E, 99,79 % de cobertura, 4,5 de 6 brechas | 4 (conclusión 1: M3.1 = 75,0 %; conclusión 3: 660 pruebas y 99,79 % en `v4.0-Inc4`; conclusión 5: 28 E2E); Tablas 8 y 21 |
| Conclusión: 100 % de integraciones por PR, 6 releases, PDCA de 12 dominios | 4 (conclusión 4); Tablas 44, 56 y 57 |
| Conclusión: sin piloto en posta, WhatsApp simulado, INC-5 no construido | 1.2 «Alcance y límites»; Tabla 12 |
| QR al video demostrativo (Google Drive) | Anexo B (URL del video) |
| El propio póster como anexo del informe | Anexo G y Figura 139 |
| Integrantes y afiliación (Porras R., Auqui T., Huamani J.; NRC 30173; docente) | Portada del informe |

## Correspondencia de referencias

| Póster | Informe |
| --- | --- |
| [1] ENDES 2025 (INEI) | [8] |
| [2] DIRESA Junín (conjunto de datos) | [10] |
| [3] Westgard et al. | [7] |
| [4] Nunkesser | [1] |
| [5] Sommerville | [12] |
| [6] Heeager y Nielsen | [2] |
| [7] Santos et al. | [6] |

## Imágenes usadas

| Figura | Origen | Tratamiento |
| --- | --- | --- |
| Logo del proyecto | `pmv_fastapi/app/web/icono.svg` | Copia sin cambios |
| Logo de la universidad | `entregables/semana-15/img/logo_uc.png` | Copia sin cambios |
| Fig. 2 | `.claude/diagramas/png/53_s6_c4_contenedores_fastapi.png` | Recorte (sin el título ni la nota lateral ni el cuadro de GitHub) y se borró de la imagen la etiqueta cortada del arco hacia GitHub Actions |
| Fig. 9, Inc. 1 | `entregables/semana-10/evidencias/software/RF04_inc1_1_seguimiento_escritorio.png` | Recorte de la parte superior |
| Fig. 9, Inc. 3 | `entregables/semana-10/evidencias/software/VIS35_inc3_1_visitas_desglose_escritorio.png` | Recorte de la parte superior |
| Fig. 9, Inc. 4 | `entregables/semana-10/evidencias/software/HIST44_inc4_1_alertas_barreras_criticas_escritorio.png` | Recorte que excluye la columna de celulares |
| QR | Generado con `generar_qr.py` (segno) | Local |

Los gráficos de barras (Figs. 1, 3 a 7) son HTML/CSS con los valores de las tablas anteriores; no hay datos adicionales.

## Resincronización con el informe final (02/12/2026)

Cambios de numeración respecto de la versión anterior de esta tabla:

| Elemento | Antes | Ahora |
| --- | --- | --- |
| Matriz unificada de trazabilidad SCM | Tabla 45 | Tabla 55 |
| Indicadores SCM antes y después del PDCA | Tabla 46 | Tabla 56 |
| Cuadro PDCA de 12 dominios | Tabla 47 | Tabla 57 |
| Ingeniería inversa | Anexo F, Tabla 52 | Sección 3.4.3.2, Tablas 49 a 54 y Figura 133 (el Anexo F solo remite al PDF) |
| Workflows, trabajos de `ci.yml`, secrets y suite de GitHub | no existían | Sección 3.4.3.1, Tablas 45 a 48 |
| Póster | no figuraba | Anexo G, Figura 139 |

Las Tablas 1 a 44 y las secciones 1 a 3.4.2 no cambiaron de número, de modo que sus filas siguen vigentes. Las tres incoherencias señaladas en la versión anterior quedaron resueltas en el informe y no afectan al póster: 660 pruebas y 99,79 % corresponden a `v4.0-Inc4` (30/10/2026) y 690 pruebas y 99,46 % a `v4.0.1` (nota tras la Tabla 21); la conclusión 3 ya indica nivel 2 en PLAN, CM y VER y nivel 1 en ESTIM, PQA, VAL y CAR, como la Tabla 36; el contraste 7,1:1 se retiró del informe y no figura en el póster. El commit de la ingeniería inversa sigue siendo `b5b1c26`, así que las cinco cifras del bloque IV no cambian, y «12 paquetes» ya aparece en el informe (Tabla 49 y Figura 133).

## Discrepancias con el informe final

El póster no se modificó. Todas las cifras del póster verificadas aparecen en el informe nuevo con el mismo valor. Quedan estas observaciones:

1. **M3.1 = 4,5/6.** El informe expresa el valor como 75,0 % (Tabla 8, conclusión 1). «4,5 de 6» es la lectura del póster de ese 75,0 % (cuatro brechas completas y una parcial = 4,5 de 6), no una frase literal del informe.
2. **Pruebas.** El póster cita solo 660 pruebas y 99,79 % (`v4.0-Inc4`), que es coherente con el informe, pero no menciona las 690 pruebas y el 99,46 % de `v4.0.1` que el informe cita en la conclusión 3. No es un error; es una cifra del informe que el póster omite.
3. **Fecha de la Fig. 7.** La columna «16/11» del póster corresponde a «Al 16/11 (con T-026)» de la Tabla 56; el informe la rotula con el año completo (16/11/2026). El póster usa solo «16/11».
4. **Reportes de la ingeniería inversa.** El póster dice «7 archivos de salida (JSON, CSV, DOT, SVG)»: el informe (Tabla 49) lista además el informe en `.md` y el script `.py`, de modo que son 8 filas y 7 archivos de datos y gráficos; la cifra del póster cuenta solo estos últimos.
