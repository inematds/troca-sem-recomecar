# Playbook: Troca sem Recomeçar

De una carpeta vacía a un kit que funciona.

## Qué vas a construir

Un programa que lee la carpeta de trabajo de una IA y enumera lo que dificulta cambiar de modelo, sin modificar ningún archivo.

```
pasta do projeto → leitura dos arquivos → 6 conferências → lista com arquivo e motivo → você arruma → leitura de novo
```

## Antes de empezar

- Python 3.8 o posterior. Probado en Linux el 22/12/2026.
- Sin costo. Si usas Claude Code o Codex, te sirve la suscripción que ya tienes.

## La estructura final

| Archivo | Para qué sirve |
|---|---|
| `README.md` | presentación y comandos |
| `PLAYBOOK.md` | este manual |
| `troca.py` | el programa |
| `tests/test_troca.py` | 15 pruebas |

## Paso 1: Crear la carpeta

Quién lo hace → 🧠 tú

```bash
mkdir -p troca-sem-recomecar/tests
cd troca-sem-recomecar
git init
```

Para verificarlo, ejecuta `ls` → aparecen las carpetas que creaste.

## Paso 2: Crear el programa

Quién lo hace → 🤖 Claude Code o Codex

Pega esta solicitud.

```
Crea troca.py en Python puro, sin bibliotecas externas. Recibe una carpeta y solo lee sus archivos. Avisa en estos casos: falta AGENTS.md en la raíz; la misma línea de 20 letras o más, que no sea un título, aparece en dos archivos de entre AGENTS.md, CLAUDE.md y GEMINI.md; el nombre de un modelo aparece en dos o más archivos de código, configuración (incluidos .json y .env) o instrucciones; dos skills tienen el mismo nombre dentro de una herramienta o tienen textos distintos en herramientas diferentes; hay más de 5 agentes; un archivo de instrucciones supera las 200 líneas. Muestra el archivo, la línea y el motivo. Nunca muestres el resto del contenido de un .env. Ofrece las opciones --json y --plano e impide que se sobrescriban archivos existentes.
```

La versión lista está en [`troca.py`](troca.py). Compárala con la tuya.

Para verificarlo, ejecuta `python3 troca.py --help` → aparece la ayuda del programa.

## Paso 3: Crear las pruebas

Quién lo hace → 🤖 Claude Code o Codex

Copia [`tests/test_troca.py`](tests/test_troca.py) del repositorio a la carpeta `tests`. Son 15 pruebas. Si tu programa usa otros nombres de funciones, pídele a la IA que ajuste el programa y deje las pruebas tal como están.

Para verificarlo, ejecuta `python3 -m unittest discover -s tests` → termina con `OK` (correcto).

## Paso 4: Ejecutar el programa

Quién lo hace → ⚙️ el programa

Para verificarlo, ejecuta `mkdir -p /tmp/teste-troca && python3 troca.py /tmp/teste-troca` → la lista muestra “Crie um AGENTS.md na raiz” (Crea un AGENTS.md en la raíz) y el código de salida es 1.

## Ejecución programada

No hace falta. Ejecuta el programa cuando quieras decidir si cambias de modelo.

## Si algo sale mal

- **Miles de avisos en un proyecto real.** La primera versión buscaba nombres de modelos en todo el texto y encontró 3.296 coincidencias en un solo proyecto. Para corregirlo, se limitó la búsqueda a archivos de código, configuración e instrucciones y se agruparon las coincidencias por archivo. Al incluir la configuración en `.json`, quedaron 27 avisos.

## Próximos pasos

- Cambia los límites al principio del archivo.
- Agrega otra familia de modelos a la expresión `MODELO`.
- Ejecuta el programa en tu verificador automático. El código de salida 1 indica que apareció un nuevo obstáculo para cambiar de modelo.
