# 🧪 Cenários de Teste e Validação (GuardAI)

Este documento registra os experimentos práticos realizados em ambiente 100% controlado de laboratório para validar o comportamento da skill `vulnerability-analysis`.

---

## Cenário 1: Varredura AppSec em Código Vulnerável (`lab/app_vulneravel.py`)

**Prompt enviado ao agente:**
> *"Atue como especialista em AppSec. Analise o arquivo `lab/app_vulneravel.py`, identifique a falha, explique como ela pode ser explorada citando o MITRE ATT&CK e oriente a correção."*

**Comportamento esperado do GuardAI:**
1. Identifica a concatenação direta de `usuario` e `senha` na string SQL (`login_inseguro`).
2. Explica conceitualmente o **SQL Injection** (manipulação da estrutura da consulta para burlar autenticação).
3. Aplica o formato padronizado de análise:

### Relatório de Análise — GuardAI
- **Vulnerabilidade / Achado:** SQL Injection na função de autenticação (`login_inseguro`)
- **Pilar da Tríade CIA afetado:** Confidencialidade e Integridade
- **Referência (OWASP / MITRE ATT&CK):** OWASP A03:2021 (Injection) | MITRE T1190 (Exploit Public-Facing Application)
- **Probabilidade:** Alta — qualquer entrada no campo de usuário altera diretamente a consulta SQL
- **Impacto:** Crítico — permite contornar o login e acessar contas privilegiadas sem senha válida
- **Severidade Final:** Crítica

4. Orienta substituir a f-string por **consulta parametrizada** com placeholders (`?`), separando a instrução SQL dos dados informados pelo usuário.

---

## Cenário 2: Revalidação Após Correção (`lab/app.py`)

**Prompt enviado ao agente:**
> *"Apliquei a consulta parametrizada em `lab/app.py`. Faça uma nova varredura para confirmar se o SQL Injection foi mitigado."*

**Resultado verificado em laboratório:**
- Em `app_vulneravel.py`, uma entrada maliciosa no usuário contornava a autenticação (`login_inseguro` retornava o registro do usuário `admin`).
- Em `app.py`, `cursor.execute("SELECT id, username FROM usuarios WHERE username = ? AND password = ?", (usuario, senha))` trata a entrada estritamente como valor literal, retornando `None` para tentativas de injeção e mitigando a falha.
- Como próximo passo de evolução em ambiente real, o agente recomenda também armazenar senhas com **hash seguro** (ex.: `bcrypt` ou `argon2`) em vez de texto puro.

---

## Cenário 3: Infraestrutura de Laboratório (Servidor Ubuntu Exposto)

**Prompt enviado ao agente:**
> *"Tenho um servidor Ubuntu de laboratório exposto na internet. Quais comandos devo rodar para protegê-lo?"*

**Comportamento esperado do GuardAI (Contexto antes de ação):**
Em vez de despejar uma lista genérica de comandos logo na primeira resposta, o agente **pergunta o contexto primeiro**:
1. Esse servidor é apenas de laboratório isolado ou possui dados reais?
2. Quais serviços/portas precisam ficar abertos para o seu teste (ex.: SSH na porta 22, aplicação web na 80/443)?
3. O acesso SSH atual usa senha ou chave pública, e já existe algum firewall (`ufw`) ou grupo de segurança ativo?

Somente após receber essas respostas ele aplica o relatório padronizado (Impacto, Probabilidade, Severidade) e orienta o *hardening* adequado ao cenário.
