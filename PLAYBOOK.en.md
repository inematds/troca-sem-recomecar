# Playbook: Troca sem Recomeçar

From an empty folder to a working kit.

## What you’ll build

A program that reads an AI tool’s working folder and lists what makes it harder to switch models, without changing any files.

```
pasta do projeto → leitura dos arquivos → 6 conferências → lista com arquivo e motivo → você arruma → leitura de novo
```

## Before you start

- Python 3.8 or later. Tested on Linux on December 22, 2026.
- There’s no extra cost. If you use Claude Code or Codex, it uses your existing subscription.

## Final file layout

| File | What it’s for |
|---|---|
| `README.md` | Overview and commands |
| `PLAYBOOK.md` | This guide |
| `troca.py` | The program |
| `tests/test_troca.py` | 17 tests |

## Step 1: Create the folder

Who does it: 🧠 You

```bash
mkdir -p troca-sem-recomecar/tests
cd troca-sem-recomecar
git init
```

Run `ls` to check that the folders you created are listed.

## Step 2: Create the program

Who does it: 🤖 Claude Code or Codex

Paste this prompt:

```
Create troca.py in pure Python with no external libraries. It takes a folder as input and only reads it. Report these cases: AGENTS.md is missing from the root folder; the same line of 20 or more letters appears in two of AGENTS.md, CLAUDE.md, and GEMINI.md, excluding headings; the same model name appears in two or more code, configuration (including .json and .env), or instruction files; two skills have the same name within the same tool, or have different text across different tools; there are more than 5 agents; an instruction file is longer than 200 lines. Show the file, line number, and reason. Never show the rest of a .env file’s contents. Support --json and --plano, and refuse to overwrite an existing file.
```

The finished version is in [`troca.py`](troca.py). Compare it with yours.

Run `python3 troca.py --help` to check that the program displays its help text.

## Step 3: Create the tests

Who does it: 🤖 Claude Code or Codex

Copy [`tests/test_troca.py`](tests/test_troca.py) from the repository into the `tests` folder. There are 17 tests. If your program uses different function names, ask the AI to update the program and leave the tests as they are.

Run `python3 -m unittest discover -s tests` and check that it ends with `OK`.

## Step 4: Run the program

Who does it: ⚙️ The program

Run `mkdir -p /tmp/teste-troca && python3 troca.py /tmp/teste-troca`. The list should include “Crie um AGENTS.md na raiz” (Create an AGENTS.md file in the root folder), and the program should exit with code 1.

## Scheduling

You can run the program whenever you want to decide whether to switch models.

## When things go wrong

- **Thousands of warnings in a real project.** The first version searched all text for model names and found 3,296 matches in a single project. The fix was to search only code, configuration, and instruction files and group the results by file. With `.json` configuration files included, the count dropped to 27.

## Next steps

- Change the limits at the top of the file.
- Add another model family to the `MODELO` expression.
- Run it as part of your automated checks. Exit code 1 flags a new obstacle to switching models.
