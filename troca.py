#!/usr/bin/env python3
"""troca.py — mostra o que prende a sua pasta de trabalho a uma IA só.

Só lê: nunca apaga, move ou edita arquivo. Não usa internet nem IA.
Uso: python3 troca.py <pasta> [--json] [--plano arquivo.md]
Saída 0 = nada prende; 1 = há o que arrumar; 2 = erro de uso.
"""
import argparse, json, os, re, sys
from collections import defaultdict
from pathlib import Path

IGNORA = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build", ".next"}
INSTRUCOES = {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}
TEXTO = {".md", ".py", ".js", ".mjs", ".ts", ".sh", ".json", ".yaml", ".yml", ".toml"}
MODELO = re.compile(r"(?<![\w-])(?:claude-(?:opus|sonnet|haiku|fable)-\d[\w.\-]*|gpt-\d[\w.\-]*|gemini-\d[\w.\-]*)")
CODIGO = {".py", ".js", ".mjs", ".ts", ".sh", ".yaml", ".yml", ".toml", ".json"}  # texto e exemplo citam modelo sem depender dele
MAX_BYTES = 1_000_000
MAX_LINHAS = 200
MIN_LETRAS = 20  # linha menor que isso é título ou palavra solta
FERRAMENTAS = {".claude", ".agents", ".codex", ".gemini"}
MAX_AGENTES = 5


def arquivos(raiz):
    for base, pastas, nomes in os.walk(raiz):
        pastas[:] = sorted(p for p in pastas if p not in IGNORA)
        for n in sorted(nomes):
            p = Path(base) / n
            if (p.suffix.lower() in TEXTO or e_env(p)) and not p.is_symlink() and p.stat().st_size <= MAX_BYTES:
                yield p


def e_env(p):
    return p.name == ".env" or p.name.startswith(".env.")


def ler(p):
    return p.read_text(encoding="utf-8", errors="replace")


def nome_skill(p, texto):
    m = re.search(r"^name:\s*[\"']?([^\"'\n]+)", texto, re.M)
    return (m.group(1) if m else p.parent.name).strip().lower()


def examinar(raiz):
    raiz = Path(raiz).resolve()
    rel = lambda p: str(p.relative_to(raiz))
    achados, linhas_em, skills = [], defaultdict(set), defaultdict(list)
    instr, agentes, modelos = [], [], []
    for p in arquivos(raiz):
        t = ler(p)
        if p.name in INSTRUCOES:
            instr.append(p)
            for l in t.splitlines():
                l = " ".join(l.split())
                if len(l) >= MIN_LETRAS and not l.startswith(("#", "```", "|--")):
                    linhas_em[l].add(rel(p))
            n = len(t.splitlines())
            if n > MAX_LINHAS:
                achados.append(("instrucao-longa", rel(p), f"{n} linhas de instrução; acima de {MAX_LINHAS} fica difícil manter"))
        if p.name == "SKILL.md":
            skills[nome_skill(p, t)].append((rel(p), next((x for x in p.parts if x in FERRAMENTAS), ""), t))
        if p.parent.name == "agents" and p.suffix == ".md" and p.name not in INSTRUCOES:
            agentes.append(rel(p))
        if p.suffix.lower() in CODIGO or e_env(p) or p.name in INSTRUCOES:
            vistos = [(i, m) for i, l in enumerate(t.splitlines(), 1) for m in MODELO.findall(l)]
            if vistos:
                modelos.append((rel(p), vistos))
    if not any(p == raiz / "AGENTS.md" for p in instr):
        achados.append(("sem-agents", ".", "falta o AGENTS.md na raiz, o arquivo de instruções que várias ferramentas leem"))
    for l, onde in sorted(linhas_em.items()):
        if len(onde) > 1:
            achados.append(("regra-repetida", ", ".join(sorted(onde)), f"a mesma regra em {len(onde)} arquivos: “{l[:70]}”"))
    for n, onde in sorted(skills.items()):
        if len(onde) < 2:
            continue
        casas = defaultdict(list)
        for nome, casa, texto in onde:
            casas[casa].append((nome, texto))
        for casa, copias in sorted(casas.items()):  # repetida é dentro da mesma ferramenta; cada uma pode ter a sua
            if len(copias) > 1:
                achados.append(("skill-repetida", ", ".join(c[0] for c in copias), f"{len(copias)} skills com o nome “{n}”" + (f" em {casa}" if casa else "")))
        if len(casas) > 1 and not set.intersection(*({x for _, x in c} for c in casas.values())):
            achados.append(("skill-diferente", ", ".join(o[0] for o in onde), f"a skill “{n}” está em {len(casas)} ferramentas, com textos diferentes"))
    if len(agentes) > MAX_AGENTES:
        achados.append(("agentes-demais", ".", f"{len(agentes)} agentes; veja quais fazem o mesmo trabalho"))
    conta = defaultdict(int)
    for _, vistos in modelos:
        for m in {m for _, m in vistos}:
            conta[m] += 1
    for arq, vistos in modelos:  # só o MESMO nome em dois arquivos ou mais; um lugar só é o que se quer
        rep = [(i, m) for i, m in vistos if conta[m] > 1]
        if rep:
            ls, ms = sorted({i for i, _ in rep}), sorted({m for _, m in rep})
            achados.append(("modelo-fixo", f"{arq}:{ls[0]}", f"{', '.join(ms)} ({'linha' if len(ls) == 1 else 'linhas'} {', '.join(map(str, ls[:8]))}{'…' if len(ls) > 8 else ''})"))
    return {"pasta": raiz.name, "instrucoes": len(instr), "skills": sum(map(len, skills.values())),
            "agentes": len(agentes), "achados": [dict(tipo=a, onde=b, motivo=c) for a, b, c in achados]}


ACOES = {
    "sem-agents": "Crie um AGENTS.md na raiz com as regras que valem para qualquer IA.",
    "regra-repetida": "Deixe a regra só no AGENTS.md e, nos outros, aponte para ele.",
    "modelo-fixo": "Leve o nome do modelo para um arquivo de configuração só.",
    "skill-repetida": "Compare as cópias da mesma ferramenta e fique com uma em cada.",
    "skill-diferente": "Cada IA tem a sua cópia, mas elas não batem. Decida qual texto vale e iguale as duas.",
    "agentes-demais": "Junte os agentes que fazem o mesmo trabalho.",
    "instrucao-longa": "Separe o que é regra do que é documentação.",
}


def plano(r):
    s = [f"# O que arrumar em {r['pasta']}", "",
         f"Instruções: {r['instrucoes']} · Skills: {r['skills']} · Agentes: {r['agentes']} · Pontos: {len(r['achados'])}", ""]
    if not r["achados"]:
        return "\n".join(s + ["Nada prende esta pasta a uma IA só.", ""])
    n = 0
    for tipo, acao in ACOES.items():
        itens = [a for a in r["achados"] if a["tipo"] == tipo]
        if itens:
            n += 1
            s += [f"## {n}. {acao}", ""] + [f"- [ ] `{a['onde']}`: {a['motivo']}" for a in itens] + [""]
    return "\n".join(s)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mostra o que prende a sua pasta a uma IA só. Só lê.")
    ap.add_argument("pasta"); ap.add_argument("--json", action="store_true"); ap.add_argument("--plano")
    a = ap.parse_args(argv)
    if not Path(a.pasta).is_dir():
        print(f"Pasta não encontrada: {a.pasta}", file=sys.stderr); return 2
    r = examinar(a.pasta)
    if a.plano:
        if Path(a.plano).exists():
            print(f"Já existe: {a.plano}. Escolha outro nome.", file=sys.stderr); return 2
        Path(a.plano).write_text(plano(r), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else plano(r))
    return 1 if r["achados"] else 0


if __name__ == "__main__":
    sys.exit(main())
