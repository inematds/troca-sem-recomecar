# Playbook: Troca sem Recomeçar

Da pasta vazia ao kit funcionando.

## O que você vai construir

Um programa que lê a pasta de trabalho de uma IA e lista o que atrapalha a troca de modelo, sem mudar nenhum arquivo.

```
pasta do projeto → leitura dos arquivos → 6 conferências → lista com arquivo e motivo → você arruma → leitura de novo
```

## Antes de começar

- Python 3.8 ou mais novo. Testado em Linux em 22/12/2026.
- Custo: nenhum. Se usar o Claude Code ou o Codex, conta a assinatura que você já tem.

## A árvore final

| Arquivo | Para que serve |
|---|---|
| `README.md` | apresentação e comandos |
| `PLAYBOOK.md` | este manual |
| `troca.py` | o programa |
| `tests/test_troca.py` | 17 testes |

## Passo 1: Criar a pasta

Quem faz: 🧠 você

```bash
mkdir -p troca-sem-recomecar/tests
cd troca-sem-recomecar
git init
```

Conferência: `ls` → aparecem as pastas criadas.

## Passo 2: Criar o programa

Quem faz: 🤖 Claude Code ou Codex

Cole este pedido:

```
Crie troca.py, em Python puro, sem biblioteca externa. Ele recebe uma pasta e só lê. Avise quando: faltar AGENTS.md na raiz; a mesma linha de 20 letras ou mais, fora título, estiver em dois arquivos entre AGENTS.md, CLAUDE.md e GEMINI.md; o mesmo nome de modelo aparecer em dois ou mais arquivos de código, configuração (inclusive .json e .env) ou instrução; duas skills tiverem o mesmo nome na mesma ferramenta, ou textos diferentes em ferramentas diferentes; houver mais de 5 agentes; um arquivo de instrução passar de 200 linhas. Mostre arquivo, linha e motivo, e nunca o resto do conteúdo de um .env. Ofereça --json e --plano, e recuse gravar por cima de arquivo existente.
```

A versão pronta está em [`troca.py`](troca.py). Compare com a sua.

Conferência: `python3 troca.py --help` → mostra a ajuda do programa.

## Passo 3: Criar os testes

Quem faz: 🤖 Claude Code ou Codex

Copie [`tests/test_troca.py`](tests/test_troca.py) do repositório para a pasta `tests`. São 17 testes. Se o seu programa usa outros nomes de função, peça à IA para ajustar o programa, não os testes.

Conferência: `python3 -m unittest discover -s tests` → termina em `OK`.

## Passo 4: Rodar de verdade

Quem faz: ⚙️ programa

Conferência: `mkdir -p /tmp/teste-troca && python3 troca.py /tmp/teste-troca` → a lista traz “Crie um AGENTS.md na raiz” e a saída é 1.

## Agendamento

Não precisa. É um programa que você roda quando quer decidir.

## Quando der errado

- **Milhares de avisos num projeto real:** A primeira versão procurava nome de modelo em todo texto e achou 3.296 pontos num projeto só. A correção foi olhar só código, configuração e instruções, e juntar por arquivo. Com a configuração em `.json` incluída, ficaram 27.

## Próximos passos

- Mude os limites no começo do arquivo.
- Acrescente outra família de modelo na expressão `MODELO`.
- Rode no seu verificador automático: a saída 1 avisa quando uma amarra nova entrar.
