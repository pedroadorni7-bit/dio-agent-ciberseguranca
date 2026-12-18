# DIO Agent: mentor de cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) feita só com arquivos, sem treinar modelo.

## A especialização e o porquê

Em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção. A ideia é evitar conselhos genéricos: o risco de uma falha depende de onde o sistema está e de que dados ele guarda.

## Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro de análise (criado) |
| `skills/vulnerability-analysis/README.md` | Explicação da skill (criado) |
| `agent/knowledge/security-basics.md` | Conceitos e matriz de severidade (criado) |
| `agent/persona.md` | Modo mentor de cibersegurança (alterado) |
| `AGENTS.md` | Skill na tabela e novo conhecimento (alterado) |
| `lab/app.py` | Login de laboratório, corrigido após a análise (antes tinha SQL Injection) |

## Como rodar no Hermes

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório e entre na pasta dele.
3. No terminal aberto nessa pasta, rode `hermes`.
4. Peça: "Atue como especialista em AppSec e analise o arquivo lab/app.py."

## Melhoria escolhida

Relatório em formato fixo, com impacto, probabilidade, severidade e forma de validar, para comparar casos.

## Evidências

### Skills reconhecidas pelo agente
![Agente listando as skills](docs/evidencias/01-skills.png)

### Análise do app.py
![Relatório do SQL Injection](docs/evidencias/02-1-analise.png)
![RElatorio do SQL Injection](docs/evidencias/02-2-analise.png)

### Validação da correção
![Testes após a correção](docs/evidencias/03-correcao.png)

### Perguntas de contexto
![Agente perguntando antes de agir](docs/evidencias/04-contexto.png)