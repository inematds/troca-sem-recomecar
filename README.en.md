# Troca sem Recomeçar

[![Troca sem Recomeçar](guia/assets/banner-en.jpg)](https://inematds.github.io/troca-sem-recomecar/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Troca sem Recomeçar is a free kit for anyone who uses an AI tool like Claude Code or Codex to work in a folder. It reads the folder and shows what ties your work to a single AI tool. It looks for rules copied across files, model names scattered through the code, duplicate skills, and too many agents. You get a list of things to fix so you can switch models without starting over. The program only reads files. It leaves them where they are and keeps their contents intact.

## 📖 User guide

The full guide includes a landing page and step-by-step instructions. **https://inematds.github.io/troca-sem-recomecar/guia/en/**

To build it from scratch, see [PLAYBOOK.en.md](PLAYBOOK.en.md).

## To get started, paste this prompt into your AI tool

Open Claude Code or Codex and paste the following.

```
Read the repository at https://github.com/inematds/troca-sem-recomecar, including the README and troca.py. Explain in simple language what it looks for and check the code to confirm that it only reads files. Wait for my approval before installing or changing anything. Once I approve, download the kit into a separate folder, run the tests, and then run troca.py on this project's folder. Show me the list in order, starting with what makes it hardest to switch AI tools. For each item, tell me what you would change and why, and wait for my approval before editing. If two similar rules differ, ask me which one to follow. At the end, run it again and show me what’s left.
```

**Just want to see how it works without installing it?** Read the [guide](https://inematds.github.io/troca-sem-recomecar/guia/en/).
**Where can you download it?** You can get it directly from the repository at https://github.com/inematds/troca-sem-recomecar. There’s no installer.

## How much it costs

The guide, the kit, and the program are free, with no usage fees. The program runs on your computer, with no account and no AI. If you want help from Claude Code or Codex to organize the folder, that counts toward the limit of the plan you already have. Check the price on the official website.

- **🧠 AI:** Explains the kit, runs the scan with your OK, and helps fix one item at a time. Uses your plan's limit in Claude Code or Codex.
- **⚙️ Software, no AI:** The troca.py script reads the folder and builds the list of what to fix. It only needs Python 3.8 or later. The 17 tests also run on your computer, with no AI.

## What’s in the kit

This kit helps you find what ties your AI workspace to a single AI and know what to fix before you switch models, without starting over. Here’s what you get:

**What the program checks**

- **[Scattered rules](troca.py)**: shows the same rule copied into several instructions files and tells you if the file shared by several AI tools is missing.
- **[Scattered model names](troca.py)**: lists files and line numbers when the same Claude, GPT, or Gemini model name appears in two or more files.
- **[Duplicate skills](troca.py)**: finds skills (how-tos for specific tasks) with the same name in the same tool, or with different text across tools.
- **[Too many agents and instructions](troca.py)**: flags when there are more than 5 agents (AI helpers) or an instructions file longer than 200 lines.
- **[Fix list](troca.py)**: groups the findings by type, with location, reason, and suggested fix; shows them on screen and, if you ask, saves them to a new file.

**What's included**

- **[Ready-made prompt for your AI](README.en.md)**: guides the AI to explain the kit, run the scan with your OK, and wait for your approval before editing.
- **[Playbook](PLAYBOOK.en.md)**: teaches you to build the program from scratch, with a ready-made prompt for the AI and a check at every step.
- **[17 tests](tests/test_troca.py)**: check that the program finds each barrier, ignores what is already right, and never overwrites one of your files.

---

## Technical setup

You need **Python 3.8 or later** and only the standard library. The program runs locally without internet access or AI.

```bash
git clone https://github.com/inematds/troca-sem-recomecar.git
cd troca-sem-recomecar
python3 -m unittest discover -s tests
```

All 17 tests should pass, and the test runner should print `OK`.

### Commands

The program replies in Portuguese; ask your AI to translate the output.

| Command | What it does |
|---|---|
| `python3 troca.py ~/projetos/meu-projeto` | Shows the list on screen |
| `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md` | Writes the list to a new file and refuses to overwrite an existing file |
| `python3 troca.py ~/projetos/meu-projeto --json` | Outputs the same list in a format another program can read |

Exit code 0 means the program found nothing tying the folder to one AI tool. Exit code 1 means there are things to fix. Exit code 2 means there was a usage error.

### Files

| File | What it contains |
|---|---|
| `troca.py` | The program |
| `tests/test_troca.py` | 17 tests |

### How it decides what to flag

- It skips `.git`, `node_modules`, `venv`, `dist`, `build`, and files larger than 1 MB.
- It flags a duplicate rule when the same line appears in two instruction files and contains at least 20 letters. It skips headings.
- It looks for model names in the Claude, GPT, and Gemini families across code, configuration files (including `.json` and `.env`), and instructions. It flags a name only if it appears in at least two files.
- It flags duplicate skill names within the same tool. Each tool can have its own copy (`.claude`, `.agents`, `.codex`, `.gemini`). Across tools, it only flags copies whose text differs.
- It warns when you have more than 5 agents or when an instruction file exceeds 200 lines. You can change both limits at the top of `troca.py`.

## The process from start to finish

1. 🧠 Choose a project where you work with an AI tool.
2. ⚙️ Scan the project. `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md`
3. 🧠 Work with your AI tool to fix one item at a time and approve each change.
4. ⚙️ Run the scan again and check what’s left. `python3 troca.py ~/projetos/meu-projeto`

🧠 you · ⚙️ program

## License

MIT. Free and open content from [INEMA.CLUB](https://inema.club).
