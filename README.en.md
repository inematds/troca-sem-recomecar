# Troca sem Recomeçar

[![Troca sem Recomeçar](guia/assets/banner-en.jpg)](https://inematds.github.io/troca-sem-recomecar/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Troca sem Recomeçar is a free kit for anyone who works with an AI tool like Claude Code or Codex in a project folder. It scans the folder and shows what ties your work to a single AI tool, including rules copied across files, model names scattered through the code, duplicate skills, and too many agents. You get a list of things to fix so you can switch models without starting over. The program only reads files. It never deletes, moves, or edits anything.

## 📖 User guide

The full guide includes a landing page and step-by-step instructions at **https://inematds.github.io/troca-sem-recomecar/guia/en/**

Build it from scratch with [PLAYBOOK.en.md](PLAYBOOK.en.md).

## Get started by pasting this prompt into your AI tool

Open Claude Code or Codex and paste this prompt.

```
Read the README and troca.py in the repository at https://github.com/inematds/troca-sem-recomecar. Explain in plain language what the program looks for, and check the code to confirm that it only reads files. Wait for my approval before installing or changing anything. Once I approve, download the kit into a separate folder, run the tests, and then run troca.py against this project's folder. Show me the list in order, starting with what makes it hardest to switch AI tools. For each item, tell me what you would change and why, and wait for my approval before making any edits. If two similar rules differ, ask me which one to keep. At the end, run the program again and show me what remains.
```

**Just want to understand how it works without installing it?** Read the [guide](https://inematds.github.io/troca-sem-recomecar/guia/en/).
**Where can you download it?** There is no installer. The repository is at https://github.com/inematds/troca-sem-recomecar.

---

## Technical setup

You need **Python 3.8 or later** and its standard library. The program runs locally without internet access or AI.

```bash
git clone https://github.com/inematds/troca-sem-recomecar.git
cd troca-sem-recomecar
python3 -m unittest discover -s tests
```

All 15 tests must pass, and the test run should end with `OK`.

### Commands

The program replies in Portuguese; ask your AI to translate the output.

| Command | What it does |
|---|---|
| `python3 troca.py ~/projetos/meu-projeto` | shows the list on screen in Portuguese |
| `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md` | saves the list to a new file and refuses to overwrite an existing file |
| `python3 troca.py ~/projetos/meu-projeto --json` | outputs the same list in a format another program can read |

Exit code 0 means nothing ties the folder to a single AI tool. Exit code 1 means there are things to fix. Exit code 2 means the command was used incorrectly.

### Files

| File | What it contains |
|---|---|
| `troca.py` | the program |
| `tests/test_troca.py` | 15 tests |

### How it decides what to flag

- It skips `.git`, `node_modules`, `venv`, `dist`, `build`, and files larger than 1 MB.
- It flags a duplicate rule when the same line, with at least 20 letters, appears in two instruction files. Headings do not count.
- It looks for Claude, GPT, and Gemini model names in code, configuration (including `.json` and `.env`), and instructions. It flags a model name only if it appears in at least two files.
- It flags skills with the same name if they appear more than once in the same tool. If there is one copy per tool (`.claude`, `.agents`, `.codex`, `.gemini`), it warns only when the text differs between copies.
- It warns if there are more than 5 agents or if an instruction file has more than 200 lines. You can change both limits at the top of `troca.py`.

## The process from start to finish

1. 🧠 Choose a project where you use an AI tool.
2. ⚙️ Run the scan. `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md`
3. 🧠 Work with your AI tool to fix one item at a time and approve each change.
4. ⚙️ Run the scan again and check what remains. `python3 troca.py ~/projetos/meu-projeto`

🧠 you · ⚙️ program

## License

MIT. Free and open content from [INEMA.CLUB](https://inema.club).
