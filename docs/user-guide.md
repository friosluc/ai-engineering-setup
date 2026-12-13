# Cómo empezar un proyecto con el harness

**Guía rápida · AI Engineering Harness v0.2 · Ubuntu WSL2**

Usa esta guía para cualquier proyecto de software, investigación o aprendizaje. Si aún no tienes L1, sigue la [instalación inicial](validation/installation-recovery.md#bootstrap-in-ubuntu-under-wsl2). Si ya usas v0.1, la plantilla y esta guía se pueden usar sin reinstalar L1. El instalador y sus pruebas siguen congelados.

Accesos rápidos · [Desktop y móvil](#acceso-desde-desktop-y-móvil) · [Personalizar L2](#c3-qué-va-en-cada-proyecto-y-cómo-se-protege) · [Mantenimiento y recuperación](#c4-diagnosticar-actualizar-y-recuperar-el-harness) · [Inventario](#c5-referencia-del-repositorio)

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

Antes de confiar en un repositorio, revisa sus instrucciones, `.codex/config.toml`, `.claude/settings.json` y `.claude/settings.local.json` si existen. Comprueba permisos, sandbox, hooks y servidores MCP. Si encuentras una excepción inesperada, aclárala antes de abrir el agente.

Elige Codex para continuar en Codex Desktop o móvil, o Claude Code si quieres usar Claude Remote Control. Ambos CLI cargaron L1 y L2 en las pruebas. Evita editar los mismos archivos en dos sesiones a la vez. Para Codex, comprueba primero los [valores de usuario de Ubuntu](#codex-en-ubuntu).

```bash
# Codex
codex

# O Claude Code
claude
```

Elige un modelo disponible en tu cuenta y mantén activos los controles nativos.

### 3. Inicia o adapta el proyecto con el agente

Copia una de estas peticiones desde la raíz del proyecto. Para uno nuevo, basta con completar el objetivo. El agente revisará el contexto y pedirá solo las decisiones que no pueda deducir.

**Proyecto nuevo**

```text
Inicializa este proyecto para [objetivo y usuarios]. Aplica el L1 instalado.
Inspecciona la carpeta y adapta ~/projects/ai-engineering-setup/templates/project/AGENTS.md
como AGENTS.md raíz. Incluye solo reglas L2 útiles y comandos comprobados.
Prepara un README breve, valida lo que puedas y resume qué quedó listo.
Pregunta solo por decisiones imprescindibles. No instales paquetes ni hagas commit o push.
```

**Proyecto existente**

```text
Aplica el L1 instalado y adapta L2 sin cambiar el funcionamiento del proyecto.
Revisa Git, README, pruebas e instrucciones, incluidos AGENTS.md y CLAUDE.md.
Usa ~/projects/ai-engineering-setup/templates/project/AGENTS.md como referencia.
Crea o ajusta solo el AGENTS.md raíz con las reglas útiles para el trabajo actual.
Conserva las instrucciones existentes y los cambios locales. Si hay conflictos,
consulta solo lo imprescindible. Valida el resultado y señala cualquier bloqueo
de carga o migración pendiente. No instales paquetes ni hagas commit o push.
```

Usa el `AGENTS.md` raíz como fuente única de L2. Amplíalo cuando el trabajo lo justifique. Si ya existe un `CLAUDE.md`, sigue la [revisión de compatibilidad](#c3-qué-va-en-cada-proyecto-y-cómo-se-protege) antes de retirarlo.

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

**Codex.** El usuario confirmó el traspaso de Android a Desktop. Para repetirlo sigue estos pasos.

1. En Codex Desktop para Windows, selecciona el entorno Ubuntu conectado por WSL y abre el repositorio por su ruta Linux. Si un chat sigue en PowerShell, abre una sesión en el proyecto de Ubuntu. Comprueba el sistema, el directorio de trabajo y la revisión Git antes de editar.
2. Desde el móvil, usa la misma cuenta, espacio de trabajo y equipo conectado. Elige el chat existente por su nombre en el historial del proyecto. Dos chats pueden compartir carpeta y revisión sin compartir contexto.
3. Para verificar continuidad, deja una referencia breve y no sensible en el chat de origen y pide recuperarla en destino sin repetirla. Si no coincide, vuelve al historial y confirma el hilo antes de continuar.
4. Al volver al CLI, elige el hilo específico en el mismo entorno Ubuntu. Si aparece un bloqueo activo, termina el trabajo en el cliente que conserva la sesión y vuelve a intentarlo cuando quede libre. Evita forzar la apertura o modificar registros de sesión.

**Claude Remote Control.** Desde la sesión local de Claude Code en Ubuntu WSL2, abre [Remote Control](https://code.claude.com/docs/en/remote-control) con `/remote-control`. Confirma la conexión y abre esa sesión en la aplicación móvil de Claude con la misma cuenta. Mantén la terminal abierta. Desconecta desde el panel al terminar. El usuario confirmó que este flujo funcionó desde el móvil con ejecución en WSL2.

**Alcance de las pruebas.** Las [comprobaciones independientes](validation/multi-device.md) de Codex confirmaron el entorno WSL2 compartido. La investigación encontró dos hilos distintos y no verificó por sí sola el traspaso. En Desktop se probaron restricciones de escritura y red, pero no las aprobaciones. En móvil faltan pruebas independientes de sandbox y aprobaciones. Para operaciones sensibles, usa un entorno cuyos controles hayas comprobado.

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

**La fuente de verdad:** `~/projects/ai-engineering-setup`. El instalador despliega los siguientes archivos bajo tu HOME de Ubuntu:

| Fuente en el repositorio | Destinos administrados bajo `~` |
| --- | --- |
| `instructions/AGENTS.md` | `~/.codex/AGENTS.md`<br>`~/.claude/CLAUDE.md` |
| `skills/record-decision/SKILL.md` | `~/.agents/skills/record-decision/SKILL.md`<br>`~/.claude/skills/record-decision/SKILL.md` |
| `skills/tutor/SKILL.md` | `~/.agents/skills/tutor/SKILL.md`<br>`~/.claude/skills/tutor/SKILL.md` |
| `SANDBOX` en `harness.py` | `~/.claude/settings.json` (solo tres claves D010) |

Las copias de instrucciones y skills deben coincidir con sus fuentes. La combinación de ajustes conserva los valores ajenos al harness. Se cargan mediante las rutas nativas de cada CLI en sesiones nuevas. No copies estos archivos a cada proyecto ni los edites directamente en HOME para cambiar el harness global.

**Estado privado:** `~/.ai-engineering-setup/manifest.json` registra despliegues, rutas, hashes, permisos y operaciones pendientes. Las carpetas por ID de operación guardan originales cuando corresponde. Los respaldos pueden contener ajustes privados: no se suben a GitHub ni se sincronizan entre dispositivos.

#### Codex en Ubuntu

Configura estos [valores nativos](https://developers.openai.com/codex/config-reference/) una vez por usuario (L0). Guarda una copia privada de `~/.codex/config.toml` y revisa posibles conflictos. Conserva las demás claves y añade o ajusta estas en la raíz, antes de cualquier tabla TOML.

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"
approvals_reviewer = "user"
```

Abre una sesión nueva con `codex` en un repositorio de confianza. Consulta `/status` para revisar los permisos visibles. Si el panel omite algún valor, no lo des por confirmado. Véase la [verificación de los valores efectivos](validation/native-security.md#codex-cli-defaults-in-v02). El revisor humano recibe las solicitudes que requieren aprobación. No se solicita permiso para cada acción. Estos ajustes quedan fuera del instalador y no demuestran qué política aplica Desktop o móvil.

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

**Alternativa manual para un proyecto nuevo.** Si el agente ya creó el archivo, omite este paso. Desde la raíz del proyecto en Ubuntu WSL2, si aún no hay instrucciones locales, copia la [plantilla](../templates/project/AGENTS.md) una sola vez. Este comando evita sobrescribir un archivo existente.

```bash
cp -n ~/projects/ai-engineering-setup/templates/project/AGENTS.md ./AGENTS.md
```

Sustituye los campos entre corchetes y elimina las secciones que no apliquen. Resume el propósito y el alcance, identifica los componentes y versiones, y señala ejemplos de las convenciones locales. Para cada comando indica dónde ejecutarlo, qué resultado esperar y qué datos o archivos deben quedar intactos. Comprueba los comandos en el entorno indicado. Mantén las preferencias personales en L1. No hace falta ejecutar el instalador ni crear un `CLAUDE.md` local.

**Proyecto existente.** Revisa las instrucciones vigentes, el README y la configuración de pruebas. Si ya existe `AGENTS.md`, usa la plantilla como lista de revisión y conserva las convenciones del equipo. Si no existe, resuelve primero cualquier conflicto con instrucciones anteriores y luego adapta la plantilla. No reinicialices Git.

**Compatibilidad con Claude Code.** Por defecto, un `CLAUDE.md`, `.claude/CLAUDE.md` o `CLAUDE.local.md` en la ruta del proyecto o sus ancestros puede impedir que Claude cargue `AGENTS.md`. El archivo personal `~/.claude/CLAUDE.md` es una excepción. La carga nativa requiere 2.1.277 o posterior. Revisa reglas e importaciones con el equipo, confirma la compatibilidad de los clientes y migra las reglas del proyecto a `AGENTS.md`. Retira el `CLAUDE.md` del proyecto solo con autorización y vuelve a verificar la carga. Consulta la [documentación de Claude Code](https://code.claude.com/docs/en/memory#agentsmd).

**Verificación.** Abre sesiones nuevas desde la raíz en ambos CLI. Pide una regla personal y un comando específico del proyecto sin incluir las respuestas ni permitir lecturas manuales. Si falta alguno, revisa las versiones y los archivos que pueden interferir. Consulta la [prueba con control](validation/l2-project.md).

**Seguridad nativa (D010).** Antes de otorgar confianza, revisa especialmente `sandbox` en `.claude/settings*.json`. El proyecto podría desactivar `enabled` o `failIfUnavailable`. Desde 2.1.285, el valor personal `allowUnsandboxedCommands: false` prevalece sobre `true` del proyecto solo para esa clave. Ni `status` ni `doctor` detectan estas excepciones locales. El sandbox de Bash no cubre todas las herramientas. Consulta los [riesgos residuales](validation/native-security.md#residual-risks).

Si necesitas revisar escrituras en Claude, usa `claude --permission-mode manual`. En modo automático un clasificador puede aprobar acciones. En ambos agentes, comprueba el comando, la ruta y el motivo antes de aprobar.

**En una tarea real (L3):** especifica lo que debe cambiar, lo que debe conservarse y qué resultado demuestra que está lista. Un segundo agente puede revisar cambios sin editarlos. La revisión cruzada y el task brief son prácticas manuales opcionales, no un orquestador instalado.

### C.4. Diagnosticar, actualizar y recuperar el harness

Desde una terminal de Ubuntu, trabaja en el checkout de confianza del harness. Cierra los clientes antes de modificar archivos activos. Sigue la [guía de instalación y recuperación](validation/installation-recovery.md) para los comandos, opciones y códigos de salida.

- **Diagnóstico.** `status` compara las fuentes con los destinos. `doctor` comprueba además los requisitos de ambos proveedores, aunque solo uses uno. Ninguno verifica autenticación ni permisos efectivos.
- **Actualización.** Revisa el árbol de trabajo, incluidas las modificaciones locales. Edita las fuentes de C.1 y previsualiza `update` con `--dry-run`. Resuelve conflictos antes de aplicar los cambios aprobados. Verifica `status` y abre sesiones nuevas.
- **Recuperación.** Conserva el manifiesto y los respaldos privados. Si hay una operación pendiente, no repitas la instalación. Revisa `status` y la simulación de `rollback`. Sigue la [recuperación de la última operación](validation/installation-recovery.md#recovery) antes de autorizar la reversión. Comprueba los archivos restaurados y D010 antes de reabrir Claude.
- **Configuración manual de Codex.** El rollback de L1 no restaura `config.toml`. Compara el archivo con tu respaldo privado y revierte solo las claves autorizadas.

### C.5. Referencia del repositorio

**Contenido de v0.2.** Solo los destinos de C.1 se administran en HOME. La plantilla se adapta por proyecto.

| Archivo en el repositorio | Función |
| --- | --- |
| `README.md` | Propósito, arquitectura, inicio rápido, capacidades y límites. |
| `docs/user-guide.md` | Esta guía de uso, mantenimiento y recuperación. |
| `templates/project/AGENTS.md` | Plantilla L2 de adopción progresiva. |
| `instructions/AGENTS.md` | Fuente canónica de instrucciones L1. |
| `skills/record-decision/SKILL.md` | Reglas de ADR y registro de decisiones. |
| `skills/tutor/SKILL.md` | Reglas del tutor adaptativo. |
| `harness.py` | Instalación, sincronización, diagnóstico, recuperación y control de conflictos. |
| `tests/test_harness.py` | Regresiones del instalador en directorios personales temporales. |
| `docs/decisions.md` | Registro histórico de decisiones arquitectónicas. |
| `docs/validation/l1-instructions.md` | Evidencia de carga y aislamiento de convenciones de proyecto. |
| `docs/validation/l2-project.md` | Prueba de carga conjunta de L1 y L2 con control vacío. |
| `docs/validation/multi-device.md` | Evidencia de Desktop, móvil, continuidad y controles en WSL2. |
| `docs/validation/record-decision.md` | Pruebas de la skill ADR. |
| `docs/validation/tutor.md` | Pruebas del tutor. |
| `docs/validation/native-security.md` | Evidencia D010 y riesgos residuales. |
| `docs/validation/installation-recovery.md` | Bootstrap, flags, conflictos, journal y recuperación detallada. |
| `docs/validation/clean-wsl.md` | Validación reproducible de la revisión candidata en Ubuntu limpio. |

**Fuera del plan de este harness personal.** La ejecución en la nube, la orquestación propia, la sincronización entre entornos, la automatización adicional y los formatos obligatorios de tarea no están planificados. Cada proyecto define su propia complejidad, robustez, seguridad y validación según sus requisitos. Consulta [D015](decisions.md#d015--add-capabilities-in-response-to-actual-needs).
