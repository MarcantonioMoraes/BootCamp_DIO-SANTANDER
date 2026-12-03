# Laboratório de autenticação segura e SQL Injection

## Objetivo

Demonstrar a diferença entre uma consulta SQL vulnerável e uma consulta parametrizada, utilizando um arquivo externo para configurar as credenciais de teste.

## Estrutura

```text
lab/
├── app.py
├── credentials.json
└── lab.db
```

## Configuração das credenciais

O arquivo `credentials.json` permite definir o usuário e a senha utilizados no laboratório.

Exemplo:

```json
{
    "username": "admin",
    "password": "MinhaSenha123!"
}
```

O aplicativo lê essas informações durante a inicialização e cria a conta no banco SQLite caso ela ainda não exista.

## Execução

Na raiz do projeto:

```powershell
python .\lab\app.py
```

O programa solicita as credenciais no terminal.

A senha não aparece durante a digitação, pois é utilizado o módulo `getpass`.

## Testes

### 1. Login válido

Utilizar o usuário e a senha configurados no arquivo JSON.

Resultado esperado: login realizado com sucesso.

### 2. Senha incorreta

Utilizar o usuário correto e uma senha diferente.

Resultado esperado: acesso recusado.

### 3. SQL Injection

No campo de usuário, utilizar:

```sql
' OR '1'='1' --
```

Informar qualquer senha.

Resultado esperado na versão corrigida: acesso recusado.

## Controles de segurança

- Consultas SQL parametrizadas.
- Hash de senhas com `hashlib.scrypt`.
- Salt aleatório com `secrets`.
- Comparação segura com `hmac.compare_digest`.
- Entrada de senha oculta com `getpass`.
- Separação das credenciais do código-fonte.

## Proteção das credenciais

O arquivo `credentials.json` contém senha em texto puro. Portanto, ele deve permanecer local e não deve ser publicado no GitHub.

Adicionar ao `.gitignore`:

```gitignore
lab/credentials.json
lab/lab.db
__pycache__/
*.py[cod]
```

O arquivo de exemplo com credenciais fictícias pode ser mantido no repositório.

## Evidências dos testes

| Teste | Resultado esperado | Resultado observado |
|---|---|---|
| Login válido | Acesso permitido | A preencher |
| Senha incorreta | Acesso recusado | A preencher |
| SQL Injection | Acesso recusado | A preencher |

## Conclusão

O laboratório demonstra a importância das consultas parametrizadas e do armazenamento seguro de senhas. A separação das credenciais facilita a realização de testes com diferentes usuários sem modificar o código da aplicação.

Os resultados devem ser preenchidos após a execução efetiva dos testes.