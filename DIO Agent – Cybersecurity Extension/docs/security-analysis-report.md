# Relatório de Análise de Segurança — SQL Injection

## 1. Identificação do laboratório

**Projeto:** DIO Agent — Cybersecurity Extension  
**Área:** Application Security (AppSec)  
**Linguagem:** Python  
**Banco de dados:** SQLite  
**Ambiente:** Laboratório local e controlado

## 2. Objetivo

Demonstrar uma vulnerabilidade de SQL Injection em uma aplicação Python, compreender sua causa técnica, avaliar os riscos envolvidos e implementar uma correção utilizando consultas parametrizadas.

O exercício também demonstra boas práticas de autenticação e armazenamento de senhas.

## 3. Cenário analisado

O laboratório possui duas implementações:

- `lab/app-vulnerable.py`: versão intencionalmente vulnerável.
- `lab/app.py`: versão corrigida, com consultas parametrizadas e armazenamento seguro de senhas.

As credenciais de teste são configuradas separadamente em `lab/credentials.json`.

## 4. Vulnerabilidade identificada

**SQL Injection — CWE-89**

A vulnerabilidade ocorre quando dados fornecidos pelo usuário são incorporados diretamente a uma instrução SQL, permitindo que uma entrada seja interpretada como parte do comando.

### Causa técnica

Na implementação vulnerável, a montagem inadequada da consulta SQL permite que entradas manipuladas alterem sua lógica original.

### Classificação

- **CWE:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.
- **OWASP:** A03:2021 — Injection.

## 5. Avaliação de riscos

| Propriedade | Possível impacto |
|---|---|
| Confidencialidade | Acesso não autorizado a informações armazenadas. |
| Integridade | Possibilidade de manipulação indevida de dados. |
| Disponibilidade | Possibilidade de comprometer operações do banco de dados. |

**Probabilidade:** depende da exposição da aplicação, das entradas aceitas e dos controles existentes.

**Severidade:** deve ser definida considerando o contexto de implantação e as condições reais de exploração. Não foi atribuída pontuação CVSS neste relatório.

## 6. Medidas corretivas implementadas

Na versão corrigida (`app.py`), foram implementados:

- Consultas SQL parametrizadas.
- Hash de senhas com `hashlib.scrypt`.
- Salt aleatório gerado com `secrets`.
- Comparação de hashes com `hmac.compare_digest`.
- Entrada de senha oculta utilizando `getpass`.
- Separação das credenciais do código-fonte por meio de arquivo JSON.

### Exemplo da consulta corrigida

```python
user = connection.execute(
    """
    SELECT password_salt, password_hash
    FROM users
    WHERE username = ?
    """,
    (username,),
).fetchone()
```

Os parâmetros são enviados separadamente da instrução SQL, impedindo que o conteúdo informado seja interpretado como código SQL.

## 7. Validação da correção

Conforme informado durante a execução do laboratório, os testes da versão corrigida foram realizados com sucesso.

| Teste | Resultado esperado | Resultado informado |
|---|---|---|
| Login com credenciais válidas | Acesso permitido | Aprovado |
| Login com senha incorreta | Acesso recusado | Aprovado |
| Tentativa de SQL Injection | Acesso recusado | Aprovado |

A comparação prática com a versão vulnerável deve ser documentada separadamente, caso ainda não tenha sido executada.

## 8. Conclusão

O laboratório demonstra como uma implementação inadequada de consultas SQL pode comprometer a segurança de uma aplicação.

A adoção de consultas parametrizadas elimina a possibilidade de interpretar entradas do usuário como parte da instrução SQL nesse ponto da aplicação.

Também foram aplicadas boas práticas de armazenamento e verificação de senhas.

O exercício contribui para o aprendizado de AppSec, análise de vulnerabilidades, desenvolvimento seguro e documentação técnica.

## 9. Referências

- OWASP Top 10: https://owasp.org/Top10/
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- CVSS: https://www.first.org/cvss/
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html
- Python hashlib: https://docs.python.org/3/library/hashlib.html