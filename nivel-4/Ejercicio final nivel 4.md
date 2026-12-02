# Ejercicio final del nivel 4

DEMO · DATOS FICTICIOS. Usa lo visto en B4.1, B4.2, B4.3 y B4.6.

## Objetivo

Dejar programada una tarea que cada lunes por la mañana resuma qué cambió la semana anterior en una carpeta o repositorio de práctica, y deje ese resumen en un fichero para que lo revises tú. La tarea no envía ni publica nada.

## Antes de empezar

- Una copia de una carpeta de práctica con ficheros inventados y Git iniciado (puede ser la del nivel 3), fuera de OneDrive y de SharePoint.
- Claude Code instalado y con sesión iniciada.
- Si usas el router de la empresa, pide la dirección y la clave a tu equipo de IT.

## Pasos

- 1. **Skill (B4.1).** Crea `.claude/skills/resumen-semanal/SKILL.md` en la carpeta. Debe decir cuándo usarla, tomar la lista de cambios con `git log --since="1 week ago" --stat`, resumirla en pocas viñetas, escribir el resultado en `resumenes/AAAA-MM-DD.md` y decir lo que no hace: inventar, enviar, publicar ni cambiar otros ficheros. Sin cambios, lo dice en una frase.
- 2. **Revisor (B4.2).** Crea un subagente en `.claude/agents/revisor-resumen.md`, solo con las herramientas Read, Grep y Glob, que señale en el resumen lo que no se pueda comprobar en los ficheros.
- 3. **Límites (B4.2).** Añade reglas `deny` de permisos y el hook que protege ficheros. Pruébalo pidiendo que edite un fichero protegido de mentira, como `package-lock.json`.
- 4. **Prueba a mano (B4.3 y B4.6).** Haz dos cambios inventados, guárdalos en un commit y pide el resumen. Si usas el router, comprueba antes con `/status` que la sesión pasa por él.
- 5. **Método (B4.3).** Elige y justifica uno. Tarea del escritorio: ficheros de tu equipo, que debe estar encendido y con la aplicación abierta. `/schedule` o GitHub Actions: repositorio en GitHub. `claude -p` con cron: servidor propio. `/loop` no sirve: se para al cerrar la sesión.
- 6. **Programa la tarea.** Cada lunes a las 8:00 (en GitHub Actions la hora es UTC), con los permisos mínimos. Escribe la petición como para un compañero que no puede preguntarte: qué revisa, dónde deja el resultado, cómo lo comprueba y qué no hace nunca. Las pruebas con el router de tu terminal no implican que la tarea programada lo use: compruébalo según el método.

## Las cinco lecciones del resumen de prensa, aplicadas aquí

- Lo crítico por un camino determinista: la lista de cambios sale de la orden de Git.
- Comprobar antes de actuar: si ya existe el resumen de ese día, no se repite.
- Un único intento en lo que no se puede repetir: aquí no se envía nada.
- Plan B: si algo falla, queda una nota con el error para hacerlo a mano.
- Credenciales nunca en la petición, en la skill ni en el repositorio.

## Qué entregar

- La skill, el subagente y los ajustes de permisos y hook.
- El texto exacto de la petición programada, el método elegido y por qué.
- Un resumen generado por la tarea.
- La lista siguiente, marcada. Enséñaselo a tu equipo y explica tus decisiones.

## Cómo comprobarlo

- [ ] El resumen menciona los dos cambios de prueba y no inventa ninguno.
- [ ] En una semana sin cambios, lo dice en una frase.
- [ ] El intento de editar el fichero protegido queda bloqueado.
- [ ] Probada a mano una vez antes de programarla.
- [ ] La tarea aparece programada y has revisado su primera ejecución (puedes lanzarla a mano si el método lo permite).
- [ ] No hay claves ni datos reales en la petición ni en la carpeta.
- [ ] Sabes cómo pararla; desactívala al terminar la práctica.
