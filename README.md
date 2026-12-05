# Bank API

API REST de um sistema bancário, desenvolvida com **FastAPI** e **SQLAlchemy**. O projeto está **em desenvolvimento**: hoje ele já tem cadastro de usuários, login com JWT e uma rota protegida, e as operações bancárias (saldo, depósito, transferência) são os próximos passos.

## Funcionalidades

- Cadastro de usuário com validação de CPF
- Senhas armazenadas com hash (bcrypt), nunca em texto puro
- Login com geração de token JWT, com tempo de expiração
- Rota protegida, que só responde com um token válido
- Modelo de conta bancária ligado ao usuário (1 usuário : 1 conta)
- Documentação interativa gerada automaticamente (Swagger)

## Tecnologias

- Python 3.11 ou superior
- FastAPI e Uvicorn
- SQLAlchemy e SQLite
- python-jose (JWT)
- bcrypt
- validate-docbr (validação de CPF)
- python-dotenv

## Rotas

| Método | Rota | Descrição | Exige token |
|---|---|---|---|
| GET | `/` | Verifica se a API está no ar | Não |
| POST | `/usuarios` | Cadastra um novo usuário | Não |
| POST | `/login` | Login com JSON; devolve o token | Não |
| POST | `/login-form` | Login por formulário, usado pelo botão Authorize do Swagger | Não |
| GET | `/usuarios/me` | Devolve os dados do usuário logado | Sim |

Os campos aceitos em cada rota aparecem na documentação interativa, em `/docs`.

## Exemplos

### Cadastro: `POST /usuarios`

```json
{
  "nome_completo": "Maria da Silva",
  "email": "maria@exemplo.com",
  "senha": "senha12345",
  "cpf": "12345678909",
  "genero": "Feminino",
  "data_nascimento": "2000-01-15"
}
```

Use um CPF de teste válido, de um gerador de CPF. Regras de cada campo:

| Campo | Regra |
|---|---|
| `nome_completo` | 2 a 100 caracteres |
| `email` | formato de e-mail válido |
| `senha` | 8 a 100 caracteres |
| `cpf` | CPF válido (a API confere os dígitos) |
| `genero` | texto, obrigatório |
| `data_nascimento` | formato `AAAA-MM-DD` |

Resposta de sucesso (200):

```json
{
  "mensagem": "Usuário criado com sucesso!",
  "usuario_id": 1
}
```

### Login: `POST /login`

```json
{
  "email": "maria@exemplo.com",
  "senha": "senha12345"
}
```

Resposta de sucesso (200):

```json
{
  "access_token": "<token JWT>",
  "token_type": "bearer"
}
```

### Códigos de erro

| Código | Quando acontece |
|---|---|
| 400 | CPF inválido |
| 401 | E-mail ou senha incorretos, ou token ausente ou inválido |
| 409 | Dado já cadastrado (e-mail ou CPF) ou campo nulo |
| 422 | Campo fora do formato esperado (por exemplo, senha curta) |
| 500 | Erro inesperado no servidor |

## Como rodar

1. Clone o repositório e entre na pasta:

```bash
git clone https://github.com/BrendaCristiny/Bank-api.git
cd Bank-api
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto com estas variáveis:

```
SECRET_KEY=sua_chave_secreta_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Para gerar uma chave segura:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

5. Crie o banco de dados:

```bash
python create_db.py
```

6. Inicie a API:

```bash
python -m uvicorn main:app --reload
```

A API fica em `http://127.0.0.1:8000` e a documentação interativa em `http://127.0.0.1:8000/docs`.

## Como testar a rota protegida

1. Cadastre um usuário em `POST /usuarios`.
2. Clique em **Authorize** no topo do `/docs` e entre com o e-mail (campo `username`) e a senha.
3. Execute `GET /usuarios/me`. Com o token válido a resposta é 200, e sem token a resposta é 401.

## Estrutura do projeto

| Arquivo | Função |
|---|---|
| `main.py` | Cria a aplicação e registra as rotas |
| `routes.py` | Rotas da API |
| `auth.py` | Criação e verificação do token JWT |
| `models.py` | Tabelas do banco (Usuario e Conta) |
| `schemas.py` | Validação dos dados de entrada |
| `database.py` | Conexão com o banco SQLite |
| `create_db.py` | Cria as tabelas |
| `utils.py` | CPF, hash de senha e geração do número da conta |

## Próximos passos

- Criar a conta automaticamente ao cadastrar o usuário
- Consulta de saldo
- Depósito e saque
- Transferência entre contas
- Histórico de transações
- Testes automatizados com pytest

## Segurança

O arquivo `.env` e o banco `data.db` estão no `.gitignore` e não devem ser enviados ao repositório.