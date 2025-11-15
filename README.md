# Aulas Python - Projetos de Aprendizado

Este repositório contém projetos desenvolvidos durante aulas de Python, incluindo uma calculadora com interface gráfica, um sistema de clínica e análise de dados.

## 📁 Estrutura do Projeto

```
Aulas Python/
├── calculadora.py          # Calculadora com interface gráfica (KivyMD)
├── aula_1.py              # Sistema de gerenciamento de clínica
├── aula_thiago.py         # Análise de dados com Iris dataset
└── README.md              # Este arquivo
```

## 📋 Descrição dos Arquivos

### 1. **calculadora.py** 🧮
Calculadora funcional com interface gráfica moderna desenvolvida usando **KivyMD**.

![Preview da Calculadora](./preview.png)

#### Funcionalidades:
- Operações básicas: adição, subtração, multiplicação e divisão
- Cálculo de porcentagem
- Suporte a números decimais (vírgula)
- Botões para limpar (C) e deletar o último dígito (⌫)
- Interface responsiva com layout em grid

#### Dependências:
```bash
pip install kivy
pip install kivymd
```

#### Como executar:
```bash
python calculadora.py
```

---

### 2. **aula_1.py** 🏥
Sistema de gerenciamento de pacientes para clínica "VIDA+" usando banco de dados SQLite.

#### Funcionalidades:
- ✅ Cadastrar novo paciente
- 📊 Visualizar estatísticas (total, idade média, paciente mais novo/velho)
- 🔍 Buscar paciente por nome
- 📋 Listar todos os pacientes
- 💾 Persistência de dados em banco de dados SQLite

#### Dependências:
- `sqlite3` (já incluído no Python)

#### Como executar:
```bash
python aula_1.py
```

#### Menu do Sistema:
```
1 - Cadastrar Paciente
2 - Ver estatísticas
3 - Buscar Paciente
4 - Listar todos os pacientes
5 - Sair
```

---

### 3. **aula_2.py** 🤖
Introdução a Machine Learning com análise do dataset **Iris** usando TensorFlow, Pandas e Scikit-learn.

#### Funcionalidades:
- Carregamento do dataset Iris
- Divisão de dados (treino/teste)
- Normalização de dados
- Visualização de estrutura e primeiras linhas do dataset
- Exploração de features e classes

#### Dependências:
```bash
pip install tensorflow
pip install pandas
pip install scikit-learn
```

#### Como executar:
```bash
python aula_thiago.py
```

---

## 🛠️ Instalação Completa

Para instalar todas as dependências do projeto:

```bash
pip install kivy kivymd tensorflow pandas scikit-learn
```

Ou usando um arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## 📝 Requisitos

- Python 3.7+
- Bibliotecas externas (ver dependências acima)

---

## 🎓 Objetivo

Estes projetos fazem parte de exercícios práticos de aprendizado em Python, cobrindo:
- Interface gráfica com KivyMD
- Banco de dados com SQLite
- Machine Learning com TensorFlow
- Manipulação de dados com Pandas
- Boas práticas de programação orientada a objetos

---

## 📞 Contato

Desenvolvido durante aulas de Python.

---

## 📄 Licença

Projeto educacional - livre para uso e modificação.
