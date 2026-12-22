# Troca sem Recomeçar

[![Troca sem Recomeçar](guia/assets/banner-es.jpg)](https://inematds.github.io/troca-sem-recomecar/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Troca sem Recomeçar es un kit gratuito para quienes trabajan con una IA dentro de una carpeta, como Claude Code o Codex. Lee la carpeta y te muestra qué ata tu trabajo a una sola IA: reglas copiadas en varios archivos, nombres de modelos repartidos por el código, skills repetidas y demasiados agentes. Recibes una lista de lo que puedes corregir y puedes cambiar de modelo sin empezar de nuevo. El programa solo lee: no borra, mueve ni edita nada.

## 📖 Guía de uso

Guía completa (página de inicio y paso a paso): **https://inematds.github.io/troca-sem-recomecar/guia/es/**

Construir desde cero: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Para empezar: pega este pedido en tu IA

Abre Claude Code o Codex y pega:

```
Lee el repositorio https://github.com/inematds/troca-sem-recomecar (el README y troca.py). Explícame con palabras sencillas qué busca el programa y confirma en el código que solo lee. No instales ni cambies nada hasta que te dé permiso. Cuando te dé permiso, descarga el kit en una carpeta aparte, ejecuta las pruebas y luego ejecuta troca.py en la carpeta de este proyecto. Muéstrame la lista en orden, empezando por lo que más dificulta el cambio de IA. Para cada punto, dime qué cambiarías y por qué, y espera mi aprobación antes de editar. Si dos reglas parecidas tienen alguna diferencia, pregúntame cuál se debe aplicar. Al final, vuelve a ejecutar el programa y muéstrame qué queda por corregir.
```

**¿Solo quieres entender cómo funciona, sin instalar nada?** Lee la [guía](https://inematds.github.io/troca-sem-recomecar/guia/es/).
**¿Dónde puedes descargarlo?** No hay instalador. El repositorio está en https://github.com/inematds/troca-sem-recomecar.

---

## Instalación técnica

Necesitas **Python 3.8 o una versión más reciente**. El programa solo usa la biblioteca estándar y funciona en tu equipo, sin internet y sin IA.

```bash
git clone https://github.com/inematds/troca-sem-recomecar.git
cd troca-sem-recomecar
python3 -m unittest discover -s tests
```

Las 17 pruebas deben terminar en `OK`.

### Comandos

El programa responde en portugués; pídele a tu IA que traduzca la salida.

| Comando | Qué hace |
|---|---|
| `python3 troca.py ~/projetos/meu-projeto` | muestra la lista en pantalla |
| `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md` | guarda la lista en un archivo nuevo. Si el archivo ya existe, se niega a sobrescribirlo |
| `python3 troca.py ~/projetos/meu-projeto --json` | muestra la misma lista en un formato que otro programa puede leer |

El código de salida 0 indica que nada ata la carpeta a una sola IA. El 1 indica que hay algo que corregir. El 2 indica un error de uso.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `troca.py` | el programa |
| `tests/test_troca.py` | 17 pruebas |

### Cómo decide

- Ignora `.git`, `node_modules`, `venv`, `dist`, `build` y los archivos de más de 1 MB.
- Regla repetida. Busca la misma línea, con 20 letras o más, en dos archivos de instrucciones. Los títulos no cuentan.
- Nombre de modelo. Busca nombres de las familias Claude, GPT y Gemini en código, archivos de configuración (incluidos `.json` y `.env`) e instrucciones. Solo avisa si el mismo nombre aparece en dos archivos o más.
- Skill con el mismo nombre. Avisa si se repite dentro de la misma herramienta. Cada herramienta puede tener su propia copia (`.claude`, `.agents`, `.codex`, `.gemini`). En ese caso, solo avisa si los textos son distintos.
- Agentes e instrucciones largas. Avisa si hay más de 5 agentes o si un archivo de instrucciones supera las 200 líneas. Elegimos estos dos límites y puedes cambiarlos al inicio de `troca.py`.

## El proceso, de principio a fin

1. 🧠 Elige un proyecto en el que trabajes con la IA.
2. ⚙️ Ejecuta el programa para revisar la carpeta. `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md`
3. 🧠 Corrige un punto a la vez con tu IA y aprueba cada cambio.
4. ⚙️ Vuelve a ejecutar el programa y revisa qué queda por corregir. `python3 troca.py ~/projetos/meu-projeto`

🧠 tú · ⚙️ programa

## Licencia

MIT. Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).
