# 🛡️ GuardAI — DIO Agent Especializado em Cibersegurança e Análise de Vulnerabilidades

> Evolução do [**DIO Agent**](https://github.com/digitalinnovationone/dio-agent) desenvolvida para o desafio de projeto **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades** (Bootcamp Santander Cibersegurança do Zero à Prática — [DIO](https://dio.me)).

---

## 🎯 Especialização do Agente e Motivação

Neste projeto, o **DIO Agent** foi especializado no perfil **GuardAI**: um mentor de cibersegurança defensiva e AppSec (Application Security) que atua como um profissional de segurança experiente.

**Por que essa especialização foi criada?**  
Chats genéricos costumam despejar respostas prontas ou comandos de correção sem entender onde o sistema está rodando. O **GuardAI** foi estruturado para:
1. **Entender o contexto antes de agir:** faz perguntas sobre o ambiente (laboratório vs. produção, portas expostas, stack e objetivos) antes de sugerir qualquer comando.
2. **Avaliar risco de forma estruturada:** analisa **Impacto**, **Probabilidade**, **Severidade**, pilares da **Tríade CIA** e mapeia referências como **OWASP Top 10** e **MITRE ATT&CK**.
3. **Orientar a correção segura e revalidar:** explica a causa raiz da vulnerabilidade, guia a mitigação (como consultas parametrizadas) e confirma a correção em uma segunda varredura.

---

## 📁 Arquivos Criados e Alterados

| Arquivo | Tipo | O que foi feito |
|---------|------|-----------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro passo a passo que ensina o agente a investigar contexto, classificar risco no formato padrão, orientar correção e revalidar. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação humana explicando quando e como usar a skill de análise de vulnerabilidades. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, Tríade CIA (Confidencialidade, Integridade, Disponibilidade), OWASP/MITRE ATT&CK e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção **Especialização GuardAI**, definindo postura investigativa, ética defensiva e foco em análise de risco. |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrada a nova skill na tabela oficial de skills, incluído `security-basics.md` na base de conhecimento e adicionada diretriz de ética em cibersegurança. |
| [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | Criado | Código Python de laboratório (SQLite local) com login vulnerável a SQL Injection por concatenação de strings. |
| [`lab/app.py`](lab/app.py) | Criado | Versão corrigida do login utilizando consultas parametrizadas (`?`) para mitigação do SQL Injection. |
| [`lab/CENARIOS_TESTE.md`](lab/CENARIOS_TESTE.md) | Criado | Registro dos cenários testados: varredura do código vulnerável, revalidação do código corrigido e simulação de servidor Ubuntu de laboratório exposto. |

---

## 💡 Melhoria Escolhida

Entre as possibilidades de evolução do desafio, foi implementada a **padronização obrigatória do formato de saída da análise** dentro de [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md):

- Toda análise gerada pelo GuardAI segue o mesmo bloco estruturado (**Vulnerabilidade/Achado**, **Pilar da Tríade CIA afetado**, **Referência OWASP / MITRE ATT&CK**, **Probabilidade**, **Impacto** e **Severidade Final**).
- Isso permite **comparar casos diferentes** de forma objetiva — por exemplo, uma falha de SQL Injection em AppSec (`lab/app_vulneravel.py`) e um cenário de infraestrutura insegura (servidor Ubuntu de laboratório exposto na internet, documentado em `lab/CENARIOS_TESTE.md`).

---

## 🚀 Como Rodar o Agente no Harness

> **Importante:** sempre abra o harness ou o terminal **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`). Se abrir em outra pasta, o harness não carrega as instruções nem as skills do GuardAI.

### 1️⃣ Baixe ou clone este repositório
```bash
git clone https://github.com/SEU_USUARIO/guardai-dio-agent.git
cd guardai-dio-agent
```

### 2️⃣ Abra em um harness compatível com `AGENTS.md`

| Harness | Documentação oficial | Como iniciar |
|---------|----------------------|--------------|
| **Hermes** | https://hermes-agent.nousresearch.com/docs | Execute `hermes` no terminal aberto na pasta raiz do projeto |
| **Google Antigravity** | https://antigravity.google/docs | Abra a pasta do projeto como workspace |
| **Claude Code** | https://code.claude.com/docs | Execute `claude` na pasta raiz (lê o `CLAUDE.md` que aponta para `AGENTS.md`) |
| **Codex** | https://developers.openai.com/codex | Abra a pasta raiz do projeto |
| **OpenCode** | https://opencode.ai/docs | Abra a pasta raiz do projeto |

### 3️⃣ Teste os cenários do laboratório

Você pode validar o laboratório Python localmente:
```bash
python lab/app_vulneravel.py
python lab/app.py
```

E conversar com o agente usando prompts como:
- *"Atue como especialista em AppSec. Analise o arquivo `lab/app_vulneravel.py`, explique a exploração citando o MITRE ATT&CK e oriente a correção."*
- *"Corrigi o login com consulta parametrizada em `lab/app.py`. Faça uma nova varredura para confirmar que o SQL Injection foi mitigado."*
- *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?"* (confira que o agente pergunta o contexto antes de sugerir comandos).

---

## 🧩 Skills do Agente

| Skill | Para que serve | Arquivo |
|-------|----------------|---------|
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | [`skills/study-plan/SKILL.md`](skills/study-plan/SKILL.md) |
| Destravar desafio | Conduz você até a solução de um desafio, sem dar a resposta pronta | [`skills/unblock-challenge/SKILL.md`](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explica conceitos de forma simples, com analogias e exemplos | [`skills/explain-concept/SKILL.md`](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Responde dúvidas atuais com fontes citadas | [`skills/web-search/SKILL.md`](skills/web-search/SKILL.md) |
| Revisão de portfólio | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | [`skills/portfolio-review/SKILL.md`](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Ajuda a escolher o próximo passo na Carreira AI Builder | [`skills/ai-builder-path/SKILL.md`](skills/ai-builder-path/SKILL.md) |
| **Análise de vulnerabilidades (GuardAI)** | Analisa código vulnerável ou infraestrutura de laboratório com contexto, Tríade CIA, Impacto, Probabilidade, Severidade e MITRE ATT&CK | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |

---

## 🗂️ Estrutura do Repositório

```text
guardai-dio-agent/
├── README.md                                 Documentação do projeto GuardAI
├── AGENTS.md                                 Definição principal do agente (lida pelo harness)
├── CLAUDE.md                                 Atalho para o Claude Code
├── agent/
│   ├── persona.md                            Personalidade do DIO Agent + especialização GuardAI
│   └── knowledge/
│       ├── dio-platform.md                   Contexto sobre a plataforma DIO
│       ├── learning-experiences.md           Experiências educacionais da DIO
│       └── security-basics.md                Fundamentos de cibersegurança (Tríade CIA, Risco, Boas Práticas)
├── skills/
│   ├── README.md                             Guia de criação de skills
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── web-search/SKILL.md
│   └── vulnerability-analysis/
│       ├── README.md                         Explicação da skill GuardAI para pessoas
│       └── SKILL.md                          Roteiro defensivo seguido pelo agente
├── lab/
│   ├── app_vulneravel.py                     Login de laboratório vulnerável a SQL Injection
│   ├── app.py                                Login corrigido com consulta parametrizada
│   └── CENARIOS_TESTE.md                     Cenários de AppSec e servidor Ubuntu testados
├── images/                                   Prints dos testes práticos e análises do agente
└── docs/
    ├── glossary.md                           Glossário de termos
    └── youcom-mcp.md                         Como conectar a busca do You.com
```

---

## 📸 Evidências dos Testes em Laboratório

### 1. Teste Prático no Terminal Ubuntu (Vulnerável vs. Corrigido)
![Teste no Terminal](images/01-teste-terminal-sql-injection.png)

### 2. Análise AppSec do `lab/app_vulneravel.py` com GuardAI
![Diagnóstico SQL Injection](images/02-analise-app-vulneravel-diagnostico.png)
![Relatório Padronizado GuardAI](images/03-analise-app-vulneravel-relatorio.png)
![Orientação de Remediação](images/04-analise-app-vulneravel-remediacao.png)

### 3. Nova Varredura Confirmando a Correção em `lab/app.py`
![Revalidação App Corrigido](images/05-revalidacao-app-corrigido.png)
![Relatório Final Pós-Correção](images/06-revalidacao-relatorio-final.png)

### 4. Comparação: Chat Genérico vs. GuardAI (Contexto Antes de Agir)
Sem a skill especializada, um chat genérico já despeja comandos de firewall/SSH sem conhecer o ambiente:
![Chat Genérico sem Contexto](images/07-comparacao-chat-generico.png)

Com a skill `vulnerability-analysis`, o **GuardAI** investiga portas, acesso e isolamento antes de recomendar qualquer comando:
![GuardAI Perguntando Contexto](images/08-guardai-contexto-infraestrutura.png)
