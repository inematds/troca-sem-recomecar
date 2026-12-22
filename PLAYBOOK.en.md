# Playbook: Troca sem Recomeçar

From an empty folder to a working kit.

## What you’ll build

A program that reads an AI tool’s working folder and lists what makes it hard to switch models. It leaves your files untouched.

```
pasta do projeto → leitura dos arquivos → 6 conferências → lista com arquivo e motivo → você arruma → leitura de novo
```

## Before you start

- Python 3.8 or newer. Tested on Linux on December 22, 2026.
- No extra cost. If you use Claude Code or Codex, your existing subscription covers it.

## Final file layout

| File | What it’s for |
|---|---|
| `README.md` | overview and commands |
| `PLAYBOOK.md` | this manual |
| `troca.py` | the program |
| `tests/test_troca.py` | 15 tests |

## Step 1: Create the folder

🧠 You do this

```bash
mkdir -p troca-sem-recomecar/tests
cd troca-sem-recomecar
git init
```

Run `ls` to check that the folders you created appear.

## Step 2: Create the program

🤖 Claude Code or Codex does this

Paste this prompt:

```
Create troca.py in pure Python with no external libraries. It takes a folder as input and only reads it. Report a warning when any of the following is true: AGENTS.md is missing from the root; the same line of 20 or more letters, excluding headings, appears in two of these files: AGENTS.md, CLAUDE.md, and GEMINI.md; a model name appears in two or more code, configuration (including .json and .env), or instruction files; two skills have the same name in the same tool, or have different text in different tools; there are more than 5 agents; an instruction file is longer than 200 lines. Show the file, line number, and reason. Never show the rest of the contents of a .env file. Support --json and --plano, and refuse to overwrite an existing file.
```

Compare your version with the finished version in [`troca.py`](troca.py).

Run `python3 troca.py --help` to check that the program shows its help text.

## Step 3: Create the tests

🤖 Claude Code or Codex does this

Copy [`tests/test_troca.py`](tests/test_troca.py) from the repository into the `tests` folder. It contains 15 tests. If your program uses different function names, ask the AI to update the program so it matches the tests.

Run `python3 -m unittest discover -s tests` and check that it ends with `OK`.

## Step 4: Run the program

⚙️ The program does this

Run `mkdir -p /tmp/teste-troca && python3 troca.py /tmp/teste-troca`. The list should include “Crie um AGENTS.md na raiz” (Create an AGENTS.md file in the root), and the exit code should be 1.

## Scheduling

Run the program whenever you need to decide whether to switch models.

## Troubleshooting

- **Thousands of warnings in a real project.** The first version looked for model names in all text and found 3,296 matches in a single project. The fix limited the search to code, configuration, and instruction files and grouped matches by file. With `.json` configuration files included, the count was 27.

## Next steps

- Change the limits at the top of the file.
- Add another model family to the `MODELO` pattern.
- Run it in your automated checker. Exit code 1 flags a new obstacle to switching models.
