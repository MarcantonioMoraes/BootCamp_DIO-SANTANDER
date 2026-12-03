
# Fundamentos de Segurança da Informação

## 1. Vulnerabilidade, ameaça e risco

### Vulnerabilidade

Fraqueza em um sistema, aplicação, processo ou configuração que pode ser explorada e comprometer sua segurança.

Exemplo: uma aplicação que monta consultas SQL concatenando diretamente dados fornecidos pelo usuário.

### Ameaça

Evento, agente ou circunstância capaz de explorar uma vulnerabilidade e causar danos.

Exemplo: uma pessoa tentando explorar uma falha de SQL Injection.

### Risco

Possibilidade de uma ameaça explorar uma vulnerabilidade e produzir consequências negativas.

A avaliação de risco deve considerar probabilidade e impacto.

## 2. Tríade CIA

A segurança da informação possui três propriedades fundamentais.

### Confidencialidade

Garante que informações sejam acessadas somente por pessoas ou sistemas autorizados.

Exemplo de violação: exposição de dados pessoais de clientes.

### Integridade

Garante que informações não sejam alteradas indevidamente.

Exemplo de violação: modificação não autorizada de registros financeiros.

### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessários.

Exemplo de violação: interrupção de um serviço por ataque ou falha de infraestrutura.

## 3. Avaliação de risco

A avaliação deve considerar:

- Impacto: consequência potencial da exploração.
- Probabilidade: possibilidade de ocorrência da exploração.
- Severidade: classificação resultante da combinação desses fatores.

Uma matriz qualitativa pode utilizar os seguintes níveis:

| Impacto | Probabilidade | Severidade indicativa |
|---|---|---|
| Alto | Alta | Crítica |
| Alto | Média | Alta |
| Médio | Média | Média |
| Baixo | Baixa | Baixa |

A matriz é orientativa. A classificação final deve considerar o contexto, os controles existentes e as evidências.

## 4. Referências de segurança

### OWASP

A OWASP mantém materiais e projetos voltados à segurança de aplicações.

O OWASP Top 10 apresenta categorias importantes de riscos em aplicações web.

### CWE

Common Weakness Enumeration é uma classificação de tipos de fraquezas de software e hardware.

Exemplo: CWE-89 representa SQL Injection.

### CVSS

Common Vulnerability Scoring System fornece uma metodologia para avaliar a severidade técnica de vulnerabilidades.

Uma pontuação CVSS deve ser calculada com base em métricas justificadas, não estimada sem evidências.

### MITRE ATT&CK

Base de conhecimento que documenta táticas e técnicas utilizadas em comportamentos adversários.

A técnica T1190 (Exploit Public-Facing Application) pode ser pertinente quando um invasor explora uma aplicação exposta publicamente.

Nem toda vulnerabilidade possui correspondência direta com uma técnica ATT&CK.

## 5. Boas práticas de segurança

- Utilizar autenticação e autorização adequadas.
- Aplicar princípio do menor privilégio.
- Validar entradas e tratar saídas corretamente.
- Utilizar consultas parametrizadas em bancos de dados.
- Proteger credenciais e informações sensíveis.
- Atualizar sistemas e dependências.
- Registrar eventos relevantes.
- Realizar auditorias periódicas.
- Manter backups e planos de recuperação.
- Adotar desenvolvimento seguro desde o início.

## 6. Princípios para análise de vulnerabilidades

Uma análise profissional deve:

1. Identificar o ambiente e o escopo.
2. Confirmar a autorização dos testes.
3. Coletar evidências.
4. Identificar e classificar as falhas.
5. Avaliar impacto e probabilidade.
6. Recomendar correções.
7. Validar as medidas implementadas.

Nunca afirmar que uma vulnerabilidade foi explorada ou corrigida sem evidências suficientes.