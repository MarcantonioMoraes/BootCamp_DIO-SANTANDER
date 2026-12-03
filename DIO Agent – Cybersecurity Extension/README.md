# 🤖 DIO Agent — Cybersecurity Extension

> Extensão experimental do DIO Agent, originalmente desenvolvido pela [Digital Innovation One (DIO)](https://dio.me), com foco em Cibersegurança, AppSec e análise de vulnerabilidades.

## 📌 Sobre o projeto

O **DIO Agent** é um agente de Inteligência Artificial criado pela Digital Innovation One para acompanhar estudantes em sua jornada de aprendizado. Ele conhece as experiências da DIO, como Bootcamps, Formações, Cursos e Desafios, e ajuda a organizar estudos, praticar e planejar carreiras.

Este repositório parte do projeto original e apresenta uma **extensão desenvolvida com foco em Cibersegurança**.

O objetivo da extensão é ampliar as capacidades do agente, permitindo que ele também atue como um assistente de estudos e apoio técnico em Segurança da Informação, análise de vulnerabilidades e desenvolvimento seguro.

**Importante:** esta extensão não substitui nem representa uma versão oficial do DIO Agent. É uma contribuição experimental independente, construída a partir do projeto original.

---

## 🛡️ Extensão desenvolvida: Cibersegurança

A especialização acrescenta conhecimentos e orientações para que o agente consiga conduzir análises de segurança de maneira estruturada, didática e baseada em evidências.

### Funcionalidades adicionadas

- **Análise de vulnerabilidades:** identificação de possíveis falhas em aplicações, códigos, servidores e configurações.
- **Avaliação de riscos:** análise de impacto, probabilidade e severidade.
- **Orientação corretiva:** recomendações técnicas para corrigir vulnerabilidades.
- **Análise baseada em evidências:** diferenciação entre vulnerabilidades confirmadas, indícios e possíveis falsos positivos.
- **Segurança responsável:** consideração de contexto, objetivo, autorização e escopo antes de recomendar testes ativos.

### Nova skill

| Skill | Finalidade |
|---|---|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Orienta a identificação, avaliação e correção de falhas de segurança. |

### Base de conhecimento em Segurança da Informação

A extensão acrescenta conhecimentos sobre:

- Vulnerabilidades, ameaças e riscos.
- Tríade CIA: confidencialidade, integridade e disponibilidade.
- OWASP e CWE.
- CVSS e classificação de severidade.
- MITRE ATT&CK.
- Princípios de desenvolvimento seguro.

---

## 🧪 Laboratório prático: SQL Injection

Como parte da especialização, foi planejado um laboratório local utilizando Python e SQLite para demonstrar uma vulnerabilidade de SQL Injection e sua correção.

O exercício contempla:

1. Análise de uma aplicação com consulta SQL vulnerável.
2. Identificação da causa da vulnerabilidade.
3. Avaliação de impacto e riscos.
4. Implementação de consultas parametrizadas.
5. Armazenamento de senhas utilizando hash com `scrypt`.
6. Testes comparativos entre a implementação vulnerável e a corrigida.

O laboratório utiliza um banco SQLite local e credenciais fictícias para os testes.

**Os testes devem ser realizados exclusivamente em ambiente controlado e autorizado.**

Documentação: `docs/laboratorio-sql-injection.md`.

---

## 🧠 Engenharia de agentes de IA

Um dos objetivos deste projeto é demonstrar como podemos especializar um agente de IA sem precisar treinar um novo modelo de linguagem.

A extensão utiliza:

- **Skills:** instruções específicas para executar tarefas de determinado domínio.
- **Base de conhecimento:** arquivos Markdown com conceitos e referências técnicas.
- **Persona:** orientações que definem o comportamento esperado do agente.
- **AGENTS.md:** instruções centrais para orientar o funcionamento do agente no projeto.

Essa organização permite ampliar as capacidades do agente por meio de contexto, conhecimento e instruções estruturadas.

---

## ✨ Funcionalidades originais do DIO Agent

As funcionalidades originais continuam fazendo parte do projeto.

| Skill | Para que serve |
|---|---|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo. |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz o estudante até a solução de um desafio. |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos. |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes. |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Analisa portfólios e projetos. |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orienta a jornada na carreira AI Builder. |

---

## 🚀 Tecnologias e conceitos utilizados

| Tecnologia ou conceito | Aplicação |
|---|---|
| Python | Desenvolvimento do laboratório de autenticação. |
| SQLite | Banco de dados local para os testes. |
| JSON | Configuração das credenciais de laboratório. |
| Markdown | Documentação, skills e base de conhecimento. |
| Git e GitHub | Versionamento e publicação do projeto. |
| Hermes Agent | Harness utilizado para executar e testar o agente. |
| OWASP | Referência para segurança de aplicações. |
| CWE | Classificação de fraquezas de software. |
| CVSS | Avaliação de severidade de vulnerabilidades. |
| MITRE ATT&CK | Referência de técnicas e comportamentos adversários. |

---

## 🗂️ Estrutura do repositório

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── .gitignore
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── explain-concept/
│   ├── web-search/
│   ├── portfolio-review/
│   └── ai-builder-path/
├── lab/
│   ├── app.py
│   ├── app-vulnerable.py
│   ├── credentials.example.json
│   └── lab.db
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    ├── laboratorio-sql-injection.md
    └── security-analysis-report.md
```

**Observação:** `credentials.json` e `lab.db` são arquivos locais e não devem ser publicados. O banco é gerado durante a execução do laboratório.

---

## 🔐 Segurança e responsabilidade

A extensão adota alguns princípios importantes:

- Não presumir autorização para testar sistemas.
- Identificar o escopo antes de recomendar testes ativos.
- Evitar atividades que possam causar indisponibilidade.
- Não expor credenciais ou informações sensíveis.
- Não afirmar que uma vulnerabilidade foi confirmada sem evidências.
- Não declarar uma correção validada sem testes.

O propósito é incentivar o aprendizado técnico e a aplicação de práticas responsáveis de segurança.

---

## 👨‍💻 Créditos e autoria

### Projeto original

O DIO Agent é um projeto da **Digital Innovation One (DIO)**.

Repositório original: https://github.com/digitalinnovationone/dio-agent

A estrutura original, a proposta de mentoria educacional e as funcionalidades preexistentes são mantidas como referência deste trabalho.

### Extensão de Cibersegurança

Esta extensão foi desenvolvida como uma contribuição independente sobre o projeto original.

As atividades de especialização incluem:

- Criação de uma skill de análise de vulnerabilidades.
- Construção de uma base de conhecimento em Segurança da Informação.
- Personalização das instruções e da persona do agente.
- Integração das novas funcionalidades ao arquivo `AGENTS.md`.
- Desenvolvimento de laboratório prático de SQL Injection.
- Documentação dos testes e das medidas corretivas.

O objetivo é aplicar conceitos de Engenharia de Agentes de IA à área de Cibersegurança.

---

## 📚 Referência ao projeto original

Para conhecer a proposta original, as instruções de instalação e as funcionalidades educacionais do DIO Agent, consulte o repositório oficial:

[Digital Innovation One — DIO Agent](https://github.com/digitalinnovationone/dio-agent)

---

**Projeto independente de extensão e aprendizado em Cibersegurança.**