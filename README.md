# Sistema de Gerenciamento de Biblioteca

Sistema CRUD (Create, Read, Update, Delete) completo desenvolvido em Python para gerenciar uma biblioteca de livros.

## Autores

- **Elias Araújo** - [GitHub](https://github.com/Elias-ara)

## Sobre o Projeto

Este sistema foi desenvolvido como projeto final da disciplina de Programação I - Python do curso de Bacharelado em Engenharia de Software-UNIFSA. O objetivo é implementar um sistema de gerenciamento completo que permite cadastrar, visualizar, atualizar e remover registros de livros em uma biblioteca (CRUD).

## Funcionalidades

O sistema oferece as seguintes operações:

### 1. Cadastrar Novo Livro (CREATE)

- Adiciona um novo livro ao sistema
- Campos solicitados:
  - Título do livro
  - Autor
  - Ano de publicação
  - Disponibilidade para empréstimo
- Validações implementadas:
  - Título e autor não podem estar vazios
  - Ano deve estar entre 1000 e 2025
  - Disponibilidade deve ser 's' (sim) ou 'n' (não)

### 2. Listar Todos os Livros (READ)

- Exibe todos os livros cadastrados no sistema
- Mostra informações completas de cada livro:
  - ID único
  - Título
  - Autor
  - Ano de publicação
  - Status de disponibilidade
- Exibe o total de livros cadastrados

### 3. Atualizar Informações (UPDATE)

- Permite editar informações de livros existentes
- Opções de atualização:
  - Atualizar apenas o título
  - Atualizar apenas o autor
  - Atualizar apenas o ano
  - Atualizar apenas a disponibilidade
  - Atualizar todos os campos de uma vez
- Busca por ID do livro

### 4. Remover Livro (DELETE)

- Remove um livro do sistema
- Solicita confirmação antes de excluir
- Busca por ID do livro

### 5. Gerar Relatório

- Apresenta estatísticas completas da biblioteca:
  - Total de livros cadastrados
  - Quantidade de livros disponíveis e emprestados (com percentuais)
  - Ano médio de publicação
  - Livro mais antigo e mais recente
  - Quantidade de livros por autor

### 6. Sair do Sistema

- Encerra o programa de forma segura

## Requisitos Técnicos Implementados

### Funções Implementadas (6 funções principais)

1. `cadastrar_livro()` - Cadastro de novos livros
2. `listar_livros()` - Listagem de todos os livros
3. `atualizar_livro()` - Atualização de livros existentes
4. `remover_livro()` - Remoção de livros
5. `gerar_relatorio()` - Geração de relatórios e estatísticas
6. `menu()` - Menu principal do sistema

### Estruturas de Dados

- **Lista de dicionários**: Armazena todos os livros cadastrados
- **Dicionário por livro**: Contém id, título, autor, ano e disponibilidade
- **ID único**: Sistema de identificação automática e incremental

### Estruturas de Controle

- **Repetição**: `while` para o menu principal e validações, `for` para percorrer livros
- **Condicionais**: `if`, `elif`, `else` para controle de fluxo e validações
- **Entrada/Saída**: `input()` para entrada de dados e `print()` para exibição

### Boas Práticas

- Código organizado e bem indentado
- Comentários explicativos em todas as funções
- Nomes de variáveis e funções significativos
- Mensagens amigáveis ao usuário
- Validações robustas de entrada de dados
- Docstrings em todas as funções

## Como Executar

### Pré-requisitos

- Python 3.6 ou superior instalado

### Passos para execução

1. Clone o repositório:

```bash
git clone https://github.com/Elias-ara/projeto-final-python-Elias-ara.git
cd projeto-final-python-Elias-ara
```

2. Execute o programa:

```bash
python Projeto.py
```

ou

```bash
python3 Projeto.py
```

## Exemplos de Uso

### Exemplo 1: Cadastrar um livro

```
Escolha a opção: 1
Título do livro: Dom Casmurro
Autor: Machado de Assis
Ano de publicação: 1899
Disponível para empréstimo? (s/n): s
[SUCESSO] Livro 'Dom Casmurro' cadastrado com sucesso! (ID: 1)
```

### Exemplo 2: Listar livros

```
Escolha a opção: 2

LISTA DE LIVROS CADASTRADOS
==================================================

ID: 1
Título: Dom Casmurro
Autor: Machado de Assis
Ano: 1899
Status: Disponível
--------------------------------------------------

Total de livros: 1
```

### Exemplo 3: Gerar relatório

```
Escolha a opção: 5

📊 RELATÓRIO DA BIBLIOTECA
==================================================

📚 Total de livros cadastrados: 3
✅ Livros disponíveis: 2 (66.7%)
❌ Livros emprestados: 1 (33.3%)

📅 Ano médio de publicação: 1950
📖 Livro mais antigo: Dom Casmurro (1899)
📖 Livro mais recente: 1984 (1949)

✍️  Livros por autor:
   • Machado de Assis: 2 livro(s)
   • George Orwell: 1 livro(s)
```

## 🎨 Diferenciais Implementados

- Validações em todas as entradas
- Sistema de relatórios com estatísticas detalhadas
- Mensagens de confirmação antes de ações críticas
- Cálculo de percentuais e médias
- Agrupamento de livros por autor
- Identificação de livros mais antigos e recentes

---

**Desenvolvido por Elias Araújo**
