# Fundamentos de Cibersegurança (GuardAI)

Este documento reúne os conceitos fundamentais de segurança da informação usados pelo **DIO Agent (GuardAI)** ao orientar análises de vulnerabilidades em código e infraestrutura.

---

## 1. Vulnerabilidade, Ameaça e Risco

Muitas pessoas usam esses três termos como sinônimos, mas eles têm papéis bem diferentes:

- **Vulnerabilidade:** é uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada.
  - *Exemplo:* montar uma consulta SQL concatenando diretamente o texto digitado pelo usuário (SQL Injection) ou deixar a porta SSH aberta para toda a internet com senha fraca.
- **Ameaça:** é qualquer agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar dano (um atacante, um malware ou até uma falha humana).
  - *Exemplo:* um bot automatizado varrendo a internet em busca de formulários vulneráveis ou servidores expostos.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio ou ao sistema.
  - *Fórmula conceitual:* `Risco = Probabilidade × Impacto`

> **Resumo prático:** sem vulnerabilidade ou sem ameaça, o risco diminui. O trabalho defensivo consiste em reduzir vulnerabilidades e controlar a exposição às ameaças.

---

## 2. A Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança avalia quais pilares da informação podem ser afetados:

| Pilar | O que garante | Exemplo de violação |
|-------|---------------|---------------------|
| **Confidencialidade** | Apenas pessoas ou sistemas autorizados acessam os dados. | Vazamento de banco de dados de usuários por SQL Injection. |
| **Integridade** | Os dados e sistemas não são alterados de forma indevida ou sem autorização. | Atacante modifica registros financeiros ou altera arquivos do servidor. |
| **Disponibilidade** | Os sistemas e dados continuam acessíveis quando usuários legítimos precisam deles. | Ataque de negação de serviço (DoS) ou ransomware que tira o servidor do ar. |

---

## 3. Como Avaliar Severidade

Para comparar casos de forma consistente, o agente classifica cada achado combinando dois eixos:

- **Impacto (Baixo / Médio / Alto / Crítico):** qual o estrago caso a falha seja explorada (dados expostos, perda de controle administrativo, parada de serviço)?
- **Probabilidade (Baixa / Média / Alta):** quão fácil e provável é a exploração dado o contexto atual (serviço exposto à internet, ausência de autenticação, exploit público)?
- **Severidade Final (Baixa / Média / Alta / Crítica):** resultado combinado do impacto com a probabilidade no ambiente analisado.

---

## 4. Referências de Mercado Utilizadas na Análise

- **OWASP Top 10:** lista os riscos mais críticos de segurança em aplicações web (como *Broken Access Control* e *Injection*).
- **MITRE ATT&CK:** base de conhecimento que cataloga táticas e técnicas reais usadas por adversários, útil para entender *como* uma falha pode ser explorada e *como* detectá-la.
  - *Exemplo em AppSec:* **T1190 — Exploit Public-Facing Application** (exploração de aplicação exposta, como formulários de login vulneráveis a SQL Injection).

---

## 5. Boas Práticas Defensivas Essenciais

1. **Nunca confie em entradas do usuário:** valide, sanitize e utilize sempre **consultas parametrizadas** (*prepared statements*) ao acessar bancos de dados.
2. **Princípio do Menor Privilégio:** cada usuário, conta de banco de dados ou processo deve ter apenas as permissões estritamente necessárias.
3. **Defesa em Profundidade:** não dependa de apenas uma camada; combine firewall, autenticação forte (MFA), controle de acesso e código seguro.
4. **Redução da Superfície de Ataque:** feche portas desnecessárias, desative serviços não utilizados e mantenha o sistema operacional e dependências atualizados.
5. **Logs e Monitoramento:** registre eventos relevantes (tentativas de login, erros anômalos, alterações críticas) sem expor senhas ou segredos nos logs.
6. **Segurança em Ambiente de Laboratório:** todo teste ofensivo ou simulação deve ocorrer exclusivamente em códigos e servidores próprios e isolados.
