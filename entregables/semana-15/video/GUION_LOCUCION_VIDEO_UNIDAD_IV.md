# Guion de locución del video de la Unidad IV — Anemia Junín

- **Video:** `exportados/semana-15/Porras-Auqui-Huamani-video-unidad-IV.mp4` (4 min 35 s, 1920×1080, **sin audio**).
- **Uso:** el video ya tiene los rótulos; este guion es la voz en off que se graba encima.
- **Tiempos:** salen de `tiempos_escenas.json`.
- **Ritmo:** cada bloque está calculado para unas 2,2 palabras por segundo, un ritmo pausado. Si sobra tiempo, se hace una pausa al final del bloque; no hay que rellenar.
- **Apertura:** sigue la indicación del docente, empezar con un dato y un «¿Sabías que…?».
- **Locutores:** el reparto es una sugerencia y se puede cambiar.

| # | Tiempo | En pantalla | Locutor | Locución |
| :---: | :---: | --- | --- | --- |
| 1 | 00:00 – 00:08 | Portada | Porras R. | ¿Sabías que en Junín casi cuatro de cada diez niños menores de tres años tienen anemia? Somos Anemia Junín. |
| 2 | 00:08 – 00:35 | PMV: validación y registro con ajuste por altitud | Porras R. | Y el problema no termina en el diagnóstico: en los registros de la DIRESA Junín, el 53,7 % de los niños se queda sin dosaje de control a los seis meses. Por eso construimos este sistema. En el producto mínimo viable, el sistema rechaza los datos fuera de rango y, al registrar, ajusta la hemoglobina por la altitud y clasifica la anemia de forma automática. |
| 3 | 00:35 – 00:46 | Incremento 2: agenda normativa del niño | Auqui T. | En el Incremento 2, cada niño recibe su agenda de controles según su edad y su tratamiento, como indica la norma técnica. |
| 4 | 00:46 – 01:03 | Incremento 3: registro sin conexión | Auqui T. | El Incremento 3 responde a la conectividad de las postas rurales: sin internet, el registro se guarda en una cola local del navegador y se sincroniza solo cuando vuelve la conexión. |
| 5 | 01:03 – 01:39 | Incremento 4: alerta por barreras críticas | Auqui T. | En el Incremento 4, el personal registra las barreras familiares que dificultan el tratamiento, y las críticas generan una alerta priorizada. Este es el software en producción, en su versión 4.0.1. Ahora veamos la Unidad IV: cómo gestionamos su configuración en GitHub para que cada cambio sea controlado, revisado y trazable. |
| 6 | 01:39 – 02:07 | GitHub Issues: lista de RFC y RFC #18 | Huamani J. | Todo cambio empieza como una solicitud formal, una RFC, en GitHub Issues: registramos siete, de la #14 a la #20. Por ejemplo, la RFC #18 indica el módulo afectado, el impacto, el riesgo y los criterios de aceptación; el Leader la evaluó y la marcó como aprobada. |
| 7 | 02:07 – 02:17 | Plantilla `change_request.md` | Huamani J. | La plantilla de solicitud de cambio está versionada en el propio repositorio, así todas las RFC siguen la misma estructura. |
| 8 | 02:17 – 02:49 | PR #36 aprobada e historial de pull requests | Huamani J. | Después, el cambio entra por pull request. La #36 usa la plantilla con la Definición de Terminado, enlaza el cambio y tiene la revisión aprobada de un par antes de integrarse en develop. Desde que activamos el ruleset, main y develop exigen al menos una aprobación para integrar. |
| 9 | 02:49 – 03:13 | Ramas `main` y `develop`; PR #31 de release | Porras R. | Para las versiones aplicamos GitFlow: main es producción y develop es integración. Las diecisiete ramas ya integradas se limpiaron, dejando una etiqueta de respaldo. La pull request #31 es una release: el trabajo integrado en develop llega a main. |
| 10 | 03:13 – 03:23 | Etiquetas semánticas | Porras R. | Cada incremento tiene su etiqueta semántica, desde v1.0-PMV hasta v4.0-Inc4, más el parche v4.0.1. |
| 11 | 03:23 – 03:40 | Release v4.0.1 con artefacto | Porras R. | La release 4.0.1 es un parche de rendimiento: trae sus notas de versión y adjunta el reporte de calidad del CI, con 690 pruebas y 99,46 % de cobertura de líneas. |
| 12 | 03:40 – 03:51 | GitHub Actions: ejecuciones | Huamani J. | Con GitHub Actions, cada pull request ejecuta Ruff, las pruebas unitarias, de integración, de arquitectura y de extremo a extremo, y construye la imagen Docker. |
| 13 | 03:51 – 04:11 | PR #29 en rojo y luego en verde | Huamani J. | En la pull request #29, el pipeline detectó un error de formato y bloqueó el cambio. Tras corregirlo pasó a verde, con los trabajos de calidad y pruebas e imagen. El despliegue a producción solo se ejecuta en main. |
| 14 | 04:11 – 04:26 | `ci.yml` | Huamani J. | En ci.yml, el filtro de rutas hace que el pipeline solo se ejecute cuando cambia el software, y los trabajos se encadenan hasta el despliegue en Render. |
| 15 | 04:26 – 04:35 | Cierre: trazabilidad | Porras R. | Así, cada versión desplegada se rastrea hasta la solicitud de cambio que la originó. Muchas gracias. |

## Lectura de términos

| Término | Cómo leerlo |
| --- | --- |
| v4.0.1 | «versión cuatro punto cero punto uno» |
| v1.0-PMV | «versión uno punto cero, PMV» |
| RFC | «erre, efe, ce» o «solicitud de cambio» |
| ci.yml | «ci punto yaml» |
| Ruff | «raf» |

## De dónde sale cada dato

Todos los datos que se dicen salen del informe final (`entregables/semana-15/Informe_Unidad_IV_Anemia_Junin.md`):

| Dato | Fuente en el informe |
| --- | --- |
| «Casi cuatro de cada diez» | ENDES 2025, 39,0 % en niños de 6 a 35 meses de Junín (sección 1 y [8]) |
| 53,7 % sin dosaje de control a los 6 meses | Tabla 4 (DIRESA Junín, sección 1.2) |
| 7 RFC (#14 a #20) | Sección 3.4.1 |
| 690 pruebas y 99,46 % | Release `v4.0.1` (sección 3.4.2 y nota tras la Tabla 21). Son cifras de esa versión: `v4.0-Inc4` tuvo 660 pruebas y 99,79 %. |
| Trabajos del CI y filtro de rutas | Sección 3.4.3.1 |

## Unir la voz con el video

1. Grabar la locución en un solo audio (por ejemplo `locucion.m4a`), respetando los tiempos de la tabla.
2. Unirla al video sin volver a codificar la imagen:

```powershell
ffmpeg -i Porras-Auqui-Huamani-video-unidad-IV.mp4 -i locucion.m4a -map 0:v -map 1:a -c:v copy -c:a aac -shortest Porras-Auqui-Huamani-video-unidad-IV-voz.mp4
```
