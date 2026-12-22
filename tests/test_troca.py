import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import troca

REGRA = "Sempre rode os testes antes de dizer que terminou a tarefa."

class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); self.r = Path(self.d.name)
    def tearDown(self): self.d.cleanup()
    def poe(self, nome, txt):
        p = self.r / nome; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(txt)
    def tipos(self): return {a["tipo"] for a in troca.examinar(self.r)["achados"]}

    def test_pasta_limpa(self):
        self.poe("AGENTS.md", REGRA); self.assertEqual(self.tipos(), set())
    def test_sem_agents(self):
        self.poe("CLAUDE.md", REGRA); self.assertEqual(self.tipos(), {"sem-agents"})
    def test_regra_repetida(self):
        self.poe("AGENTS.md", REGRA); self.poe("CLAUDE.md", REGRA); self.assertEqual(self.tipos(), {"regra-repetida"})
    def test_modelo_fixo_com_linha(self):
        self.poe("AGENTS.md", REGRA); self.poe("a.py", "x=1\nm='gpt-9.1-teste'\n"); self.poe("b.py", "m='gpt-9.1-teste'")
        self.assertEqual(troca.examinar(self.r)["achados"][0]["onde"], "a.py:2")
    def test_nome_de_produto_nao_e_modelo(self):
        self.poe("AGENTS.md", "Use o claude-code e o gemini-cli."); self.poe("a.py", "claude-v2.json claude-code-20261216"); self.poe("b.py", "x-gpt-9"); self.assertEqual(self.tipos(), set())
    def test_modelo_num_lugar_so_esta_certo(self):
        self.poe("AGENTS.md", REGRA); self.poe("config.toml", "m='gpt-9'\nn='gpt-8'"); self.assertEqual(self.tipos(), set())
    def test_texto_que_cita_modelo_nao_conta(self):
        self.poe("AGENTS.md", REGRA); self.poe("a.md", "gpt-9"); self.poe("b.md", "gpt-9"); self.assertEqual(self.tipos(), set())
    def test_skill_repetida(self):
        self.poe("AGENTS.md", REGRA)
        for x in "ab": self.poe(f"skills/{x}/SKILL.md", "---\nname: capa\n---\n")
        self.assertEqual(self.tipos(), {"skill-repetida"})
    def test_modelo_em_json_e_env(self):
        self.poe("AGENTS.md", REGRA); self.poe("c.json", '{"m": "gpt-9"}'); self.poe(".env", "CHAVE=segredo123\nMODELO=gpt-9")
        r = troca.examinar(self.r); self.assertEqual({a["onde"] for a in r["achados"]}, {".env:2", "c.json:1"})
        self.assertNotIn("segredo123", troca.plano(r))
    def test_regra_curta_repetida(self):
        for n in ("AGENTS.md", "CLAUDE.md"): self.poe(n, "# Regras do projeto inteiro\nNunca apague arquivo sem perguntar.\n")
        a = troca.examinar(self.r)["achados"]; self.assertEqual([x["tipo"] for x in a], ["regra-repetida"])
    def test_skill_igual_em_duas_ferramentas_esta_certa(self):
        self.poe("AGENTS.md", REGRA)
        for x in (".claude", ".agents"): self.poe(f"{x}/skills/capa/SKILL.md", "---\nname: capa\n---\n")
        self.assertEqual(self.tipos(), set())
        self.poe(".agents/skills/capa/SKILL.md", "---\nname: capa\n---\noutra"); self.assertEqual(self.tipos(), {"skill-diferente"})
    def test_tres_copias_em_duas_ferramentas(self):
        self.poe("AGENTS.md", REGRA); s = "---\nname: capa\n---\n"
        for x in (".claude/skills/a", ".claude/skills/b", ".agents/skills/a"): self.poe(f"{x}/SKILL.md", s)
        a = troca.examinar(self.r)["achados"]; self.assertEqual([x["tipo"] for x in a], ["skill-repetida"])
        self.assertNotIn(".agents", a[0]["onde"])
    def test_modelos_diferentes_nao_sao_repeticao(self):
        self.poe("AGENTS.md", REGRA); self.poe(".env", "M=gpt-9"); self.poe("c.json", '{"m": "gemini-9-pro"}'); self.assertEqual(self.tipos(), set())
    def test_limite_de_agentes(self):
        self.poe("AGENTS.md", REGRA)
        for i in range(5): self.poe(f".claude/agents/a{i}.md", "x")
        self.assertEqual(self.tipos(), set())
        self.poe(".claude/agents/a5.md", "x"); self.assertEqual(self.tipos(), {"agentes-demais"})
    def test_instrucao_longa(self):
        self.poe("AGENTS.md", "x\n" * 201); self.assertEqual(self.tipos(), {"instrucao-longa"})
    def test_ignora_node_modules(self):
        self.poe("AGENTS.md", REGRA); self.poe("node_modules/a.js", "gpt-9"); self.assertEqual(self.tipos(), set())
    def test_so_le_e_nao_sobrescreve(self):
        self.poe("AGENTS.md", REGRA); self.poe("p.md", "meu")
        self.assertEqual(troca.main([str(self.r), "--plano", str(self.r / "p.md")]), 2)
        self.assertEqual((self.r / "p.md").read_text(), "meu")

if __name__ == "__main__": unittest.main()
