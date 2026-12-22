# Playbook: Troca sem Recomeçar

De una carpeta vacía a un kit que funciona.

## Lo que vas a construir

Un programa que lee la carpeta de trabajo de una IA y enumera lo que dificulta cambiar de modelo, sin modificar ningún archivo.

```
carpeta del proyecto → lectura de los archivos → 6 verificaciones → lista con archivo y motivo → tú corriges → nueva lectura
```

## Antes de empezar

- Python 3.8 o posterior. Probado en Linux el 22/12/2026.
- Costo: ninguno. Si usas Claude Code o Codex, basta con la suscripción que ya tienes.

## La estructura final

| Archivo | Para qué sirve |
|---|---|
| `README.es.md` | presentación y comandos |
| `PLAYBOOK.es.md` | este manual |
| `troca.py` | el programa |
| `tests/test_troca.py` | 17 pruebas |

## Paso 1: Crear la carpeta

Quién lo hace: 🧠 tú

```bash
mkdir -p troca-sem-recomecar/tests
cd troca-sem-recomecar
git init
```

Verificación: `ls` → aparecen las carpetas creadas.

## Paso 2: Crear el programa

Quién lo hace: 🤖 Claude Code o Codex

Pega este pedido:

```
Crea troca.py en Python puro, sin bibliotecas externas. Recibe una carpeta y solo lee sus archivos. Avisa cuando falte AGENTS.md en la raíz; cuando la misma línea de 20 letras o más, sin contar los títulos, aparezca en dos de estos archivos: AGENTS.md, CLAUDE.md y GEMINI.md; cuando el mismo nombre de modelo aparezca en dos o más archivos de código, configuración (incluidos .json y .env) o instrucciones; cuando dos skills tengan el mismo nombre en la misma herramienta o tengan textos distintos en herramientas diferentes; cuando haya más de 5 agentes; o cuando un archivo de instrucciones supere las 200 líneas. Muestra el archivo, la línea y el motivo, y nunca muestres el resto del contenido de un .env. Incluye las opciones --json y --plano, e impide sobrescribir un archivo existente.
```

La versión lista está en [`troca.py`](troca.py). Compárala con la tuya.

Verificación: `python3 troca.py --help` → muestra la ayuda del programa.

## Paso 3: Crear las pruebas

Quién lo hace: 🤖 Claude Code o Codex

Copia [`tests/test_troca.py`](tests/test_troca.py) del repositorio a la carpeta `tests`. Son 17 pruebas. Si tu programa usa otros nombres de funciones, pídele a la IA que ajuste el programa y deje las pruebas tal como están.

Verificación: `python3 -m unittest discover -s tests` → termina en `OK`.

## Paso 4: Ejecutar el programa

Quién lo hace: ⚙️ el programa

Verificación: `mkdir -p /tmp/teste-troca && python3 troca.py /tmp/teste-troca` → la lista muestra “Crie um AGENTS.md na raiz” (Crea un AGENTS.md en la raíz) y el código de salida es 1.

## Ejecución programada

No hace falta. Ejecuta el programa cuando quieras tomar una decisión.

## Si algo sale mal

- **Miles de avisos en un proyecto real:** La primera versión buscaba nombres de modelos en todo el texto y encontró 3296 coincidencias en un solo proyecto. La corrección fue revisar solo el código, la configuración y las instrucciones, y agrupar los avisos por archivo. Al incluir la configuración en `.json`, quedaron 27 avisos.

## Próximos pasos

- Cambia los límites al inicio del archivo.
- Agrega otra familia de modelos a la expresión `MODELO`.
- Ejecuta el programa en tu verificador automático. El código de salida 1 te avisa cuando aparece un nuevo obstáculo para cambiar de modelo.
