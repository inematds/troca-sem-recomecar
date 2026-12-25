# Troca sem Recomeçar

[![Troca sem Recomeçar](guia/assets/banner.jpg)](https://inematds.github.io/troca-sem-recomecar/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Troca sem Recomeçar é um kit gratuito para quem trabalha com uma IA dentro de uma pasta, como o Claude Code ou o Codex. Ele lê a pasta e mostra o que prende o seu trabalho a uma IA só: regras copiadas em vários arquivos, nome de modelo espalhado pelo código, skills repetidas e agentes demais. Você recebe uma lista do que arrumar e troca de modelo sem recomeçar. O programa só lê: não apaga, não move e não edita nada.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/troca-sem-recomecar/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Para começar: cole este pedido na sua IA

Abra o Claude Code ou o Codex e cole:

```
Leia o repositório https://github.com/inematds/troca-sem-recomecar (o README e o troca.py). Me explique em linguagem simples o que ele procura e confirme no código que ele só lê. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta separada, rode os testes e depois rode o troca.py na pasta deste projeto. Me mostre a lista em ordem, começando pelo que mais atrapalha a troca de IA. Para cada item, diga o que você mudaria e por quê, e espere a minha aprovação antes de editar. Se duas regras parecidas tiverem diferença, me pergunte qual vale. No fim, rode de novo e me mostre o que sobrou.
```

**Quer só entender, sem instalar?** Leia o [guia](https://inematds.github.io/troca-sem-recomecar/guia/).
**Onde baixar?** Não há instalador. O repositório é https://github.com/inematds/troca-sem-recomecar.

## Quanto custa

O guia, o kit e o programa são gratuitos, sem cobrança por uso. O programa roda no seu computador, sem conta e sem IA. Se quiser ajuda do Claude Code ou do Codex para arrumar a pasta, conta o limite do plano que você já tem. Confira o preço no site oficial.

- **🧠 IA:** Explica o kit, roda a leitura com o seu sim e ajuda a arrumar um item por vez. Gasta o limite do seu plano no Claude Code ou no Codex.
- **⚙️ Programa, sem IA:** O troca.py lê a pasta e monta a lista do que arrumar. Só precisa de Python 3.8 ou mais novo. Os 17 testes também rodam no computador, sem IA.

## O que vem no kit

Este kit serve para você achar o que prende a sua pasta de trabalho a uma IA só e saber o que arrumar antes de trocar de modelo, sem recomeçar do zero. Para isso, você recebe:

**O que o programa confere**

- **[Regras presas](troca.py)**: mostra a mesma regra copiada em vários arquivos de instrução e avisa se falta o arquivo comum a várias IAs.
- **[Nome de modelo espalhado](troca.py)**: aponta arquivos e linhas quando o mesmo nome de modelo Claude, GPT ou Gemini aparece em dois arquivos ou mais.
- **[Skills repetidas](troca.py)**: acha skills (receitas de tarefa) de mesmo nome na mesma ferramenta, ou com textos diferentes entre ferramentas.
- **[Excesso de agentes e instruções](troca.py)**: avisa quando há mais de 5 agentes (ajudantes da IA) ou um arquivo de instrução com mais de 200 linhas.
- **[Lista do que arrumar](troca.py)**: junta os avisos por tipo, com local, motivo e sugestão; mostra na tela e, se você pedir, grava num arquivo novo.

**O que vem junto**

- **[Pedido pronto para a sua IA](README.md)**: orienta a IA a explicar o kit, rodar a leitura com o seu sim e esperar a sua aprovação antes de editar.
- **[Playbook](PLAYBOOK.md)**: ensina a montar o programa do zero, com um pedido pronto para a IA e uma conferência em cada passo.
- **[17 testes](tests/test_troca.py)**: conferem se o programa acha cada amarra, ignora o que está certo e não grava por cima de um arquivo seu.

---

## Instalação técnica

Pré-requisito: **Python 3.8 ou mais novo**, só com a biblioteca padrão. Roda local, sem internet e sem IA.

```bash
git clone https://github.com/inematds/troca-sem-recomecar.git
cd troca-sem-recomecar
python3 -m unittest discover -s tests
```

Os 17 testes têm de terminar em `OK`.

### Comandos

| Comando | O que faz |
|---|---|
| `python3 troca.py ~/projetos/meu-projeto` | mostra a lista na tela |
| `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md` | grava a lista num arquivo novo; se ele já existir, recusa |
| `python3 troca.py ~/projetos/meu-projeto --json` | mesma lista para outro programa ler |

Saída 0: nada prende a pasta. Saída 1: há o que arrumar. Saída 2: erro de uso.

### Arquivos

| Arquivo | O que tem |
|---|---|
| `troca.py` | o programa |
| `tests/test_troca.py` | 17 testes |

### Como ele decide

- Ignora `.git`, `node_modules`, `venv`, `dist`, `build` e arquivos acima de 1 MB.
- Regra repetida: a mesma linha, com 20 letras ou mais, em dois arquivos de instrução. Títulos não contam.
- Nome de modelo: em código, configuração (inclusive `.json` e `.env`) e instruções, e só quando o mesmo nome aparece em dois arquivos ou mais. O programa procura nomes das famílias Claude, GPT e Gemini.
- Skill com o mesmo nome: avisa se estiver repetida na mesma ferramenta. Cada ferramenta pode ter a sua cópia (`.claude`, `.agents`, `.codex`, `.gemini`) só gera aviso quando os textos são diferentes.
- Agentes: avisa acima de 5. Instrução longa: avisa acima de 200 linhas. Os dois limites são réguas nossas; mude-os no começo do `troca.py`.

## O processo, do início ao fim

1. 🧠 Escolha um projeto em que a IA trabalha.
2. ⚙️ Rode a leitura. `python3 troca.py ~/projetos/meu-projeto --plano arrumar.md`
3. 🧠 Com a sua IA, arrume um item por vez e aprove cada mudança.
4. ⚙️ Rode de novo e confira o que sobrou. `python3 troca.py ~/projetos/meu-projeto`

🧠 você · ⚙️ programa

## Licença

MIT. Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).
