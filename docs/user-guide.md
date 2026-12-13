# Cómo empezar un proyecto con el harness

**Guía rápida · AI Engineering Harness v0.2 · preparación · Ubuntu WSL2**

Usa esta guía para cualquier proyecto de software, investigación o aprendizaje. Si aún no tienes L1, sigue la [instalación inicial](validation/installation-recovery.md#bootstrap-in-ubuntu-under-wsl2). Si ya usas v0.1, la plantilla y esta guía se pueden usar sin reinstalar L1. El instalador y sus pruebas siguen congelados.

Accesos rápidos · [Desktop y móvil](#acceso-desde-desktop-y-móvil) · [Personalizar L2](#c3-qué-va-en-cada-proyecto-y-cómo-se-protege) · [Mantenimiento y recuperación](#c4-diagnosticar-actualizar-y-recuperar-el-harness) · [Inventario](#c5-referencia-completa-del-repositorio-y-resolución-de-problemas)

## A. Inicio de un proyecto (una sola vez)

### 1. Abre o crea el repositorio

Desde Warp, en Ubuntu principal (no PowerShell ni Ubuntu-Harness-Test). Sustituye `my-project` por el nombre real.

**Proyecto nuevo:**

```bash
mkdir -p ~/projects/my-project
cd ~/projects/my-project
git init -b main
```

**Proyecto existente:** entra en su carpeta con `cd ~/projects/my-project`. Si aún no lo tienes localmente, clónalo con `git clone <URL>` desde `~/projects` y entra en la carpeta creada. No vuelvas a inicializar Git.

### 2. Abre un agente desde esa carpeta

Si necesitas continuar desde Desktop o móvil, el flujo comprobado es Codex con Ubuntu conectado. Para trabajar en la terminal, elige Codex o Claude Code según tu cuenta y modelo disponible. Ambos CLI cargaron L1 y L2 en las pruebas. Evita que dos sesiones editen los mismos archivos a la vez.

```bash
# Codex
codex --sandbox workspace-write --ask-for-approval on-request -c 'approvals_reviewer="user"'

# O Claude Code
claude --model opus
```

Confía únicamente en repositorios que conozcas. Si Opus no está disponible, selecciona un modelo incluido en tu plan. No desactives los controles nativos.

### 3. Define el proyecto y aprueba el arranque

Puedes usar este ejemplo para un proyecto nuevo. En uno existente, parte de una tarea concreta y de las reglas vigentes. Adopta L2 cuando resuelva una necesidad del proyecto y tengas autorización.

```text
Quiero desarrollar [qué y para quién].
El primer resultado útil debe ser [entregable].
Restricciones: [lenguaje, requisitos, plazo, etc.].
Inspecciona el repositorio y propón el enfoque más simple,
el alcance inicial y cómo validarlo. Señala riesgos y dudas
relevantes. No implementes todavía ni instales dependencias.
```

Revisa la propuesta; cuando estés de acuerdo, envía:

```text
Apruebo el plan. Crea o actualiza README.md, AGENTS.md y
.gitignore según corresponda. En AGENTS.md incluye solo las
reglas del proyecto y los comandos de validación conocidos.
Implementa el primer entregable aprobado y valida el resultado.
Pide autorización para instalar dependencias. No hagas commit ni push.
```

El README describe el proyecto y cómo ejecutarlo. Usa el `AGENTS.md` de la raíz como única fuente de reglas L2. Antes de inicializarlo, revisa la [sección C.3](#c3-qué-va-en-cada-proyecto-y-cómo-se-protege), especialmente si ya existe un `CLAUDE.md`.

## B. Ciclo de trabajo (cada tarea)

### 4. Trabaja por entregables pequeños

Desde la raíz del proyecto, abre un agente como en el paso 2. Si ya tienes un commit inicial y el árbol está limpio, puedes crear una rama con `git switch -c feature/task-name`. Da una tarea concreta:

```text
Objetivo: [qué necesito].
Alcance: [qué puede cambiar y qué debe conservarse].
Listo cuando: [resultado observable].
Implementa y ejecuta las comprobaciones pertinentes.
Reporta cambios, pruebas y limitaciones. No hagas commit ni push.
```

Deja que el agente trabaje de forma autónoma dentro del alcance. Para una tarea simple basta una petición breve. El formato anterior es opcional.

### 5. Revisa y guarda el resultado

Si el cambio tiene riesgo o impacto importante, sal del primer agente y abre el otro desde la misma carpeta. Pídele: «Revisa los cambios de forma independiente contra el objetivo. Reporta defectos, riesgos y pruebas faltantes. No modifiques archivos». Devuelve los hallazgos al implementador si hay correcciones.

En la terminal normal, revisa y versiona solo los archivos que aceptaste:

```bash
git status --short
git diff
# Sustituye las rutas por los archivos reales aprobados
git add -- <archivos-aprobados>
git diff --cached
git commit -m "feat: implement first deliverable"
```

No uses `git add -A` a ciegas. No incluyas credenciales, `.env`, datos privados ni salidas de ejecución no revisadas.

### 6. Publica o retoma el trabajo

Para un proyecto nuevo, si quieres respaldarlo en GitHub, crea un repositorio privado vacío (sin README, licencia ni .gitignore) y, solo si no existe `origin`, ejecuta:

```bash
git remote add origin <URL-DEL-REPO>
git push -u origin main
```

Para continuar un proyecto existente, abre su carpeta, revisa `git status` y la rama activa. Si está limpia y tiene remoto, sincroniza con `git pull --ff-only` cuando corresponda. Abre el agente y pídele leer README.md, AGENTS.md y el estado de Git antes de la siguiente tarea. Publica cambios aprobados con `git push` (o `git push -u origin <rama>` si es nueva).

**Skills cuando las necesites.** Pide «Usa record-decision para redactar esta decisión» (autoriza aparte registrarla) o «Usa tutor para enseñarme este tema paso a paso». No tienes que activar ninguna skill para programar normalmente.

**Recuerda:** el agente implementa y verifica; tú decides y autorizas acciones importantes. Si el harness necesita mantenimiento, hazlo en `~/projects/ai-engineering-setup`, no en cada proyecto.

### Acceso desde Desktop y móvil

1. En Codex Desktop para Windows, selecciona el entorno Ubuntu conectado por WSL y abre el repositorio por su ruta Linux. Si un chat sigue en PowerShell, abre una sesión en el proyecto de Ubuntu. Comprueba el sistema, el directorio de trabajo y la revisión Git antes de editar.
2. Desde el móvil, usa la misma cuenta, espacio de trabajo y equipo conectado. Elige el chat existente por su nombre en el historial del proyecto. Dos chats pueden compartir carpeta y revisión sin compartir contexto.
3. Para verificar continuidad, deja una referencia breve y no sensible en el chat de origen y pide recuperarla en destino sin repetirla. Si no coincide, vuelve al historial y confirma el hilo antes de continuar.
4. Al volver al CLI, elige el hilo específico en el mismo entorno Ubuntu. Si aparece un bloqueo activo, termina el trabajo en el cliente que conserva la sesión y vuelve a intentarlo cuando quede libre. Evita forzar la apertura o modificar registros de sesión.

Las [validaciones multidispositivo](validation/multi-device.md) confirmaron ejecución en WSL2. La continuidad del mismo hilo quedó sin demostrar. En Desktop se comprobaron restricciones de escritura y red, pero no la aprobación humana. En móvil faltan pruebas independientes del sandbox y las aprobaciones. Para operaciones sensibles, usa un entorno cuyos controles hayas comprobado.


---

## Apéndice C. Manual de usuario del harness v0.2

### C.1. Qué tenemos instalado y dónde vive

El harness reúne instrucciones reutilizables, dos skills, controles nativos y un instalador local. Cada proveedor ejecuta sus propias herramientas. Las copias de L1 se actualizan bajo demanda.

| Nivel | Qué contiene | Qué haces tú |
| --- | --- | --- |
| L0 — Infrastructure | Windows 11, Ubuntu WSL2, terminal, Git, Python y clientes CLI. | Abre Ubuntu principal y trabaja bajo `~/projects/`. |
| L1 — Personal Harness | Preferencias generales, prácticas de ingeniería, skills y despliegue. | Se instala una vez por usuario Linux; se reutiliza en todos los proyectos. |
| L2 — Project Harness | Contexto, reglas, estructura, herramientas y validación de un proyecto. | Define solo lo específico en el `AGENTS.md` del proyecto. |
| L3 — Task Context | Objetivo, alcance, restricciones y criterio de aceptación de la tarea. | Escribe la petición actual en el chat del agente. |

L2 puede especializar L1 y L3 puede precisar el trabajo autorizado. Es una jerarquía conceptual: no garantiza cómo cada proveedor resolverá todos los conflictos. Ningún nivel otorga permisos ni anula el sandbox.

**La fuente de verdad:** `~/projects/ai-engineering-setup`. El instalador despliega los siguientes siete archivos bajo tu HOME de Ubuntu:

| Fuente en el repositorio | Destinos administrados bajo `~` |
| --- | --- |
| `instructions/AGENTS.md` | `~/.codex/AGENTS.md`<br>`~/.claude/CLAUDE.md` |
| `skills/record-decision/SKILL.md` | `~/.agents/skills/record-decision/SKILL.md`<br>`~/.claude/skills/record-decision/SKILL.md` |
| `skills/tutor/SKILL.md` | `~/.agents/skills/tutor/SKILL.md`<br>`~/.claude/skills/tutor/SKILL.md` |
| `SANDBOX` en `harness.py` | `~/.claude/settings.json` (solo tres claves D010) |

Las primeras seis copias deben ser idénticas a sus fuentes (SHA-256); la séptima conserva los ajustes ajenos al harness. Se cargan mediante las rutas nativas de cada CLI en sesiones nuevas. No copies estos archivos a cada proyecto ni los edites directamente en HOME para cambiar el harness global.

**Estado privado:** `~/.ai-engineering-setup/manifest.json` registra despliegues, rutas, hashes, permisos y operaciones pendientes. Las carpetas por ID de operación guardan originales cuando corresponde. Los respaldos pueden contener ajustes privados: no se suben a GitHub ni se sincronizan entre dispositivos.

### C.2. Instrucciones, skills y contexto del proyecto

**Instrucciones globales (L1).** `instructions/AGENTS.md` define lo que se espera de ambos agentes, incluso cuando trabajas fuera de un proyecto:

- **Comunicación:** español para conversar; inglés para código, identificadores, comentarios, commits y documentación técnica, salvo convención del proyecto. Identificar Windows o WSL cuando importe; ajustar la explicación al objetivo y nivel técnico.
- **Criterio técnico:** distinguir hechos y supuestos, cuestionar errores con evidencia, comparar alternativas y riesgos; recomendar una opción dejando las decisiones importantes al usuario.
- **Autonomía:** inspeccionar el contexto real, no inventar archivos ni resultados, preservar trabajo ajeno y avanzar dentro del alcance. Preguntar solo ante ambigüedad material.
- **Autorización:** pedir permiso antes de instalar dependencias, cambiar configuración global, hacer commit, push, publicar o realizar operaciones destructivas. No repetir autorizaciones ya concedidas dentro del mismo alcance. Proteger credenciales y respetar los controles nativos.
- **Ingeniería y validación:** seguir las convenciones; KISS (simplicidad), YAGNI (no anticipar necesidades) y DRY (evitar duplicación con criterio). Usar pruebas existentes, regresiones para bugs y verificaciones adecuadas al tipo de tarea. No debilitar tests para aprobarlos. Reportar resultados, fallos y lo no comprobado.

**Las dos skills disponibles.** Una skill aporta instrucciones especializadas cuando la tarea lo requiere. No es un programa autónomo ni concede permisos. Puedes solicitarla por nombre; la selección implícita también se probó, pero no está garantizada en cada sesión.

| Skill | Cuándo usarla y qué hace |
| --- | --- |
| `record-decision` | Para decisiones duraderas de arquitectura o trade-offs. Busca el registro existente y respeta sus convenciones. Si no existe, propone `docs/decisions.md` y un ID D001. Redacta contexto, decisión, razones, alternativas, consecuencias y referencias. No inventa aprobación ni modifica instrucciones. |
| `tutor` | Para aprender, practicar, estudiar un examen o implementar con guía. Lee fuentes relevantes, adapta el nivel, explica conceptos, recorre código, guía ejercicios y revisa errores; normalmente hace una pregunta por vez. Puede entregar la solución completa si la solicitas. Al terminar el modo tutor vuelve al trabajo normal. No guarda notas ni ejecuta experimentos sin autorización. |

**Estados de un ADR:** `Proposed` (en evaluación), `Accepted` (decisión aprobada), `Deferred` (aplazada explícitamente), `Superseded` (reemplazada por otra aceptada, con enlaces entre ambas). Aprobar una decisión y autorizar escribirla son acciones distintas. Se conserva el historial.

Ejemplos de peticiones dentro de cualquiera de los dos agentes:

```text
Usa record-decision para redactar un ADR sobre SQLite vs. una
base remota. Solo borrador; no escribas archivos.

Usa tutor para practicar punteros en C++, un ejercicio a la vez.
Ahora sal del modo tutor e implementa la solución aprobada.
```

### C.3. Qué va en cada proyecto y cómo se protege

**Estructura recomendada, no obligatoria:** un proyecto nuevo no necesita una copia del instalador ni de las skills. Usa los archivos que realmente requiera el trabajo.

```text
~/projects/my-project/
  README.md           # Purpose, setup, usage
  AGENTS.md           # Project-specific rules (L2)
  .gitignore          # Exclusions appropriate to the project
  docs/decisions.md   # Only if meaningful decisions arise
  ...                # Source, tests, dependencies as needed
```

**Proyecto nuevo.** Desde la raíz del proyecto en Ubuntu WSL2, si aún no hay instrucciones locales, copia la [plantilla](../templates/project/AGENTS.md) una sola vez. Este comando evita sobrescribir un archivo existente.

```bash
cp -n ~/projects/ai-engineering-setup/templates/project/AGENTS.md ./AGENTS.md
```

Sustituye los campos entre corchetes y elimina las secciones que no apliquen. Resume el propósito y el alcance, identifica los componentes y versiones, y señala ejemplos de las convenciones locales. Para cada comando indica dónde ejecutarlo, qué resultado esperar y qué datos o archivos deben quedar intactos. Comprueba los comandos en el entorno indicado. Mantén las preferencias personales en L1. No hace falta ejecutar el instalador ni crear un `CLAUDE.md` local.

**Proyecto existente.** Revisa las instrucciones vigentes, el README y la configuración de pruebas. Si ya existe `AGENTS.md`, usa la plantilla como lista de revisión y conserva las convenciones del equipo. Si no existe, resuelve primero cualquier conflicto con instrucciones anteriores y luego adapta la plantilla. No reinicialices Git.

**Compatibilidad con Claude Code.** Por defecto, un `CLAUDE.md`, `.claude/CLAUDE.md` o `CLAUDE.local.md` en la ruta del proyecto o sus ancestros puede impedir que Claude cargue `AGENTS.md`. El archivo personal `~/.claude/CLAUDE.md` es una excepción. Revisa las reglas e importaciones con el equipo antes de migrarlas. Conserva el archivo existente hasta acordar su retirada y verificar que los clientes utilizados admiten la carga nativa. Evita duplicar reglas o crear enlaces y archivos puente. Consulta la [documentación de Claude Code](https://code.claude.com/docs/en/memory#agentsmd).

**Verificación.** Abre sesiones nuevas desde la raíz en ambos CLI. Pide una regla personal y un comando específico del proyecto sin incluir las respuestas ni permitir lecturas manuales. Si falta alguno, revisa las versiones y los archivos que pueden interferir. Consulta la [prueba con control](validation/l2-project.md).

**Seguridad nativa (D010).** Las instrucciones orientan; los permisos y el sandbox son los que restringen acciones. En Ubuntu, usa los comandos del paso 2. Codex emplea `workspace-write`, `on-request` y revisor humano explícito en ese comando; el instalador no modifica su `config.toml`. El agente puede solicitar escalamiento: revisa comando, ruta y motivo, y autoriza solo la acción necesaria.

En Claude, el instalador mantiene estos tres valores dentro de `settings.json`, sin reemplazar hooks, permisos u otros ajustes:

```json
"sandbox": {
  "enabled": true,
  "failIfUnavailable": true,
  "allowUnsandboxedCommands": false
}
```

Activan el sandbox de Bash, exigen que esté disponible y prohíben omitirlo mediante solicitudes de ejecución no sandboxed. Para trabajo que requiera revisar las escrituras personalmente, puedes iniciar `claude --model opus --permission-mode manual` (modo usado en la prueba de rechazo humano). En auto mode un clasificador puede aprobar acciones sin consultarte.

**Límites importantes:** el sandbox de Claude cubre Bash, no todos los file tools, MCP ni hooks; estos dependen de sus permisos. Comandos con `!` pueden ejecutarse fuera del sandbox. Codex puede permitir destinos temporales y solicitar permisos adicionales. WSL comparte recursos con Windows. No es una frontera de aislamiento completa entre proyectos; las restricciones de red no se validaron. No desactives las protecciones para evitar una solicitud o un error.

**En una tarea real (L3):** especifica lo que debe cambiar, lo que debe conservarse y qué resultado demuestra que está lista. Un segundo agente puede revisar cambios sin editarlos. La revisión cruzada y el task brief son prácticas manuales opcionales, no un orquestador instalado.

### C.4. Diagnosticar, actualizar y recuperar el harness

**No es parte de iniciar un proyecto.** Usa estos comandos solo para administrar L1 desde Ubuntu principal, en una terminal normal y como usuario no root. Cierra los agentes antes de modificar sus archivos globales. El instalador exige un HOME existente fuera del checkout, sin enlaces, y usa Python estándar (mínimo validado 3.13).

```bash
cd ~/projects/ai-engineering-setup
python3 -B harness.py status --home "$HOME"
python3 -B harness.py doctor --home "$HOME"
```

| Comando | Qué hace |
| --- | --- |
| `status` | Compara copias y claves D010, muestra despliegues y estado pendiente. |
| `doctor` | Evalúa la preparación de ambos proveedores aunque solo uses uno. Revisa PATH y perfiles alternativos. Busca python3, git, codex, claude, bwrap, socat. No verifica login ni enforcement. |
| `install` | Instala o adopta archivos conformes y registra una base. No instala paquetes ni inicia sesión. |
| `update` | Sincroniza fuentes revisadas con un despliegue ya registrado. |
| `rollback` | Revierte la última entrada del historial (no todo el historial). |

Códigos de salida: **0** = operación o comprobación correcta; **1** = diferencias o avisos de entorno; **2** = error, bloqueo o recuperación pendiente. `status` puede dar 0 sin una instalación registrada. En nuestro entorno principal ya se adoptaron los archivos manuales conformes.

**Actualizar L1.** Edita las fuentes de C.1 en el checkout del harness. No cambies el instalador ni sus pruebas para adaptar preferencias. Antes de aplicar la actualización, revisa el estado Git y los cambios de la fuente canónica (locales o recibidos de un checkout confiable). El instalador lee el árbol de trabajo, no necesariamente el último commit. Después de aprobar los cambios:

```bash
python3 -B harness.py update --home "$HOME" --dry-run
# Solo si la simulación muestra los cambios esperados:
python3 -B harness.py update --home "$HOME"
python3 -B harness.py status --home "$HOME"
```

Abre sesiones nuevas para comprobar el comportamiento actualizado. Si aparece `conflict`, detente y compara las copias; conserva las modificaciones locales y reconcílialas. `--replace` (solo install/update) autoriza sustituir todos los conflictos listados; nunca lo uses por defecto. Previsualiza antes con `--replace --dry-run` y requiere autorización expresa.

**Recuperar L1.** Conserva el manifiesto y los respaldos privados. Previsualiza qué archivos se restaurarían o retirarían en la última operación. Si algo no coincide, detente y revisa la [guía de recuperación](validation/installation-recovery.md).

```bash
python3 -B harness.py rollback --home "$HOME" --dry-run
# Solo si la vista previa es segura y autorizada:
python3 -B harness.py rollback --home "$HOME"
```

Si una edición ajena (p. ej. `theme`) bloquea la reversión de los settings, y el archivo conserva D010, usa `python3 -B harness.py rollback --home "$HOME" --keep-settings --dry-run` y, tras revisar, el mismo comando sin `--dry-run`. Conserva TODO el JSON actual y consume la entrada; no lo revierte después. Otros conflictos siguen bloqueando. El rollback normal de la adopción inicial no elimina las copias manuales preexistentes. Después, comprueba el historial con `status` y los requisitos con `doctor`. Compara las diferencias con el estado previo esperado, que puede diferir de las fuentes actuales. Verifica D010 antes de volver a usar Claude.

### C.5. Referencia completa del repositorio y resolución de problemas

**Contenido previsto de v0.2.** Solo los siete destinos de C.1 se administran en HOME. La plantilla se adapta por proyecto.

| Archivo en el repositorio | Función |
| --- | --- |
| `README.md` | Propósito, arquitectura, inicio rápido, capacidades y límites. |
| `docs/user-guide.md` | Esta guía de uso, mantenimiento y recuperación. |
| `templates/project/AGENTS.md` | Plantilla L2 de adopción progresiva. |
| `instructions/AGENTS.md` | Fuente canónica de instrucciones L1. |
| `skills/record-decision/SKILL.md` | Reglas de ADR y registro de decisiones. |
| `skills/tutor/SKILL.md` | Reglas del tutor adaptativo. |
| `harness.py` | Instalación, sincronización, diagnóstico, recuperación y control de conflictos. |
| `tests/test_harness.py` | Suite de 29 regresiones del instalador; usa homes temporales. |
| `docs/decisions.md` | Registro histórico de decisiones arquitectónicas (D001–D015). |
| `docs/validation/l1-instructions.md` | Evidencia de carga y aislamiento de convenciones de proyecto. |
| `docs/validation/l2-project.md` | Prueba de carga conjunta de L1 y L2 con control vacío. |
| `docs/validation/multi-device.md` | Evidencia de Desktop, móvil, continuidad y controles en WSL2. |
| `docs/validation/record-decision.md` | Pruebas de la skill ADR. |
| `docs/validation/tutor.md` | Pruebas del tutor. |
| `docs/validation/native-security.md` | Evidencia D010 y riesgos residuales. |
| `docs/validation/installation-recovery.md` | Bootstrap, flags, conflictos, journal y recuperación detallada. |
| `docs/validation/clean-wsl.md` | Validación reproducible de la revisión candidata en Ubuntu limpio. |

**Si algo falla:**

- `Not logged in` o modelo sin créditos: inicia sesión con el CLI correspondiente en una terminal normal; en Claude selecciona `--model opus` si está disponible. No copies credenciales entre perfiles.
- `Pending operation`: no repitas install/update ni alteres el manifiesto. Ejecuta `status`, previsualiza `rollback` y sigue `installation-recovery.md`. Si settings aún no se escribió, normalmente corresponde rollback ordinario, no `--keep-settings`. El instalador intenta recuperar automáticamente fallos de despliegue; puede restaurar un estado previo más débil con aviso. El journal usa backups verificados, un lock y reemplazo atómico por archivo, no una transacción global a prueba de cortes eléctricos. Verifica D010 antes de reabrir Claude.
- El rollback ordinario bloquea un debilitamiento de D010; `--allow-d010-downgrade` existe solo para un rollback real explícitamente autorizado, no para el flujo normal ni junto a `--dry-run` o `--keep-settings`.
- Si hay permisos, enlaces, JSON inválido, backups dañados o temporales `.harness-*`, detente y consulta la guía técnica. No borres backups ni fuerces una reparación a ciegas.

- En la [última comprobación](validation/multi-device.md#workspace-cleanup), `~/projects/harness-probe.AX2fBN` seguía ocupado por Codex. Déjalo en su sitio mientras esté en uso. No interviene en la instalación.

**Fuera del plan.** La ejecución en la nube, la orquestación propia, la sincronización entre entornos, la automatización adicional y los formatos obligatorios de tarea no están planificados. Se reconsiderarán ante necesidades concretas, según [D015](decisions.md#d015--add-capabilities-in-response-to-actual-needs).

**Referencias.** [Instalación y recuperación](validation/installation-recovery.md) · [Seguridad de los CLI](validation/native-security.md) · [Validación limpia de v0.1](validation/clean-wsl.md) · [Historial de decisiones](decisions.md).
