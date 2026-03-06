# 📝 Lista de Tarefas (Python)

Este é um projeto simples de **lista de tarefas no terminal**, desenvolvido em **Python**.
O programa permite adicionar, visualizar, concluir e remover tarefas utilizando um menu interativo.

## 📋 Funcionalidades

* Adicionar uma nova tarefa com título e prioridade
* Visualizar todas as tarefas cadastradas
* Marcar uma tarefa como concluída
* Remover tarefas da lista
* Sistema de prioridades:

  * baixa
  * media
  * alta

## 🛠 Tecnologias utilizadas

* Python 3

## ▶️ Como executar o projeto

1. Clone o repositório:

```
git clone https://github.com/JoaoDevGuilherme/lista_de_tarefas.git
```

2. Acesse a pasta do projeto:

```
cd lista_de_tarefas
```

3. Execute o programa:

```
python lista_de_tarefas.py
```

## 📌 Como o programa funciona

Ao iniciar o programa, um menu será exibido no terminal:

```
--- Lista de Tarefas ---

1. Adicionar Tarefas
2. Visualizar Tarefas
3. Concluir Tarefa
4. Remover Tarefa
5. Sair
```

O usuário escolhe uma opção digitando o número correspondente.

### Estrutura das tarefas

Cada tarefa é armazenada em uma lista usando um **dicionário** com as seguintes informações:

* **titulo** → nome da tarefa
* **prioridade** → baixa, media ou alta
* **status** → pendente ou concluida

Exemplo de tarefa:

```
{
 "titulo": "Estudar Python",
 "prioridade": "alta",
 "status": "pendente"
}
```

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido para **praticar lógica de programação em Python**, utilizando conceitos como:

* listas
* dicionários
* loops
* condicionais
* interação com o usuário via terminal

## 👨‍💻 Autor

João Guilherme

GitHub:
https://github.com/JoaoDevGuilherme
