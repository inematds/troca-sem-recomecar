# Troca sem Recomeçar

[![Troca sem Recomeçar](guia/assets/banner-es.jpg)](https://inematds.github.io/troca-sem-recomecar/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Troca sem Recomeçar es un kit gratuito para quienes trabajan con una IA dentro de una carpeta, como Claude Code o Codex. Lee la carpeta y te muestra qué hace que tu trabajo dependa de una sola IA: reglas copiadas en varios archivos, nombres de modelos dispersos por el código, skills repetidas y demasiados agentes. Recibes una lista de lo que puedes corregir y puedes cambiar de modelo sin empezar de nuevo. El programa solo lee los archivos y deja todo tal como está.

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso) en **https://inematds.github.io/troca-sem-recomecar/guia/es/**

Construcción desde cero en [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Para empezar, pega esta solicitud en tu IA

Abre Claude Code o Codex y pega lo siguiente.

```
Lee el repositorio https://github.com/inematds/troca-sem-recomecar (el README y el archivo troca.py). Explícame en lenguaje sencillo qué busca el programa y confirma en el código que solo lee los archivos. No instales ni cambies nada hasta que te dé mi aprobación. Cuando te dé mi aprobación, descarga el kit en una carpeta aparte, ejecuta las pruebas y luego ejecuta troca.py en la carpeta de este proyecto. Muéstrame la lista ordenada, empezando por lo que más dificulta cambiar de IA. Para cada punto, dime qué cambiarías y por qué, y espera mi aprobación antes de editar. Si dos reglas parecidas tienen alguna diferencia, pregúntame cuál debe aplicarse. Al final, ejecuta el programa de nuevo y muéstrame qué queda por corregir.
```

**¿Solo quieres entender cómo funciona, sin instalarlo?** Lee la [guía](https://inematds.github.io/troca-sem-recomecar/guia/es/).
**¿Dónde lo descargas?** Puedes descargarlo del repositorio https://github.com/inematds/troca-sem-recomecar. El kit viene sin instalador.

---

## Instalación técnica

Necesitas **Python 3.8 o una versión más reciente**. Basta con la biblioteca estándar. El programa se ejecuta en tu equipo sin conexión a internet y sin IA.

```bash
git clone https://github.com/inematds/troca-sem-recomecar.git
cd troca-sem-recomecar
python3 -m unittest discover -s tests
```

Las 15 pruebas deben terminar con `OK` (correcto).

### Comandos

El programa responde en portugués; pídele a tu IA que traduzca la salida.

| Comando | Qué hace |
|---|---|
| `python3 troca.py ~/projetos/meu-projeto` | muestra la lista en pantalla |
| `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md` | guarda la lista en un archivo nuevo. Si el archivo ya existe, cancela la operación |
| `python3 troca.py ~/projetos/meu-projeto --json` | genera la misma lista para que otro programa pueda leerla |

El código de salida 0 indica que la carpeta puede usarse con otra IA sin cambios. El 1 indica que hay algo que corregir. El 2 indica un error de uso.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `troca.py` | el programa |
| `tests/test_troca.py` | 15 pruebas |

### Cómo decide qué señalar

- Ignora `.git`, `node_modules`, `venv`, `dist`, `build` y los archivos que superan 1 MB.
- Detecta una regla repetida cuando la misma línea, con 20 letras o más, aparece en dos archivos de instrucciones. Los títulos quedan fuera del análisis.
- Busca nombres de modelos de las familias Claude, GPT y Gemini en el código, la configuración (incluidos `.json` y `.env`) y las instrucciones. Solo los señala cuando aparecen en dos archivos o más.
- Avisa si se repite una skill con el mismo nombre dentro de una herramienta. Si hay una copia por herramienta (`.claude`, `.agents`, `.codex`, `.gemini`), solo avisa cuando los textos son distintos.
- Avisa si hay más de 5 agentes o si una instrucción supera las 200 líneas. Puedes ajustar esos dos límites al principio de `troca.py`.

## El proceso, de principio a fin

1. 🧠 Elige un proyecto en el que trabajes con IA.
2. ⚙️ Ejecuta el programa para leer la carpeta. `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md`
3. 🧠 Con tu IA, corrige un punto a la vez y aprueba cada cambio.
4. ⚙️ Ejecuta el programa de nuevo y revisa qué queda por corregir. `python3 troca.py ~/projetos/meu-projeto`

🧠 tú · ⚙️ programa

## Licencia

MIT. Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).
