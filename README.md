# 📅 Sistema de Agendamento e Gestão de Atendimentos

Aplicação web para gerenciar serviços, profissionais, pacientes/clientes, agendas e atendimentos clínicos. O sistema permite que clientes solicitem horários, profissionais organizem a agenda e registrem atendimentos, e administradores acompanhem os cadastros e indicadores. Desenvolvido em **Python**, com **Streamlit**, **SQLite** e arquitetura em camadas (**Model - DAO - Service - UI**).

[![GitHub repo](https://img.shields.io/badge/GitHub-Projeto__POO-blue?style=flat&logo=github)](https://github.com/imbreustedt/Projeto_POO)

---

## 📌 Sumário
- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades por Perfil](#-funcionalidades-por-perfil)
- [Arquitetura do Sistema](#-arquitetura-do-sistema)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Como Executar o Projeto](#-como-executar-o-projeto)
- [Estrutura de Arquivos](#-estrutura-de-arquivos)
- [Acesso Padrão](#-acesso-padrão-administrador)

---

## 🚀 Sobre o Projeto

O **Projeto POO** centraliza o fluxo de agendamento e atendimento: o profissional disponibiliza horários, o cliente solicita um serviço, o profissional confirma a solicitação e, após o atendimento, registra as informações clínicas e os serviços realizados. O sistema também oferece histórico por paciente e consultas de totais por período.

---

## 🔑 Funcionalidades por Perfil

### 🌐 Visitante (Não Autenticado)
- **Entrar no sistema**: autenticação de clientes e profissionais.
- **Abrir conta**: cadastro de novos clientes.

### 👤 Cliente
- **Meus dados**: visualização e atualização do perfil.
- **Agendar serviço**: seleção de profissional, serviço e horário disponível.
- **Meus serviços**: acompanhamento dos horários solicitados e do status de confirmação.
- **Pagar atendimento**: consulta de atendimentos pendentes e registro do pagamento no sistema.

### 🩺 Profissional
- **Meus dados**: atualização do perfil e da especialidade.
- **Abrir agenda**: criação de horários para uma data, com horário inicial, final e intervalo em minutos.
- **Minha agenda**: consulta dos horários do profissional.
- **Confirmar serviço**: aprovação de solicitações de agendamento.
- **Registrar atendimento**: registro da queixa principal, histórico de saúde, avaliação clínica e prescrição; inclusão dos serviços e quantidades realizados.
- **Totalizar meus atendimentos**: contagem dos serviços confirmados vinculados ao profissional, por intervalo de datas.
- **Histórico do paciente**: consulta dos atendimentos anteriores, incluindo dados clínicos, serviço e profissional.

### 👑 Administrador (`admin`)
- **Alterar senha**.
- **Cadastro de clientes, profissionais, serviços e horários**: operações de consulta, inclusão, edição e exclusão disponíveis nas respectivas telas.
- **Cadastro de atendimentos**: consulta e manutenção de atendimentos.
- **Total de atendimentos**: contagem de horários confirmados por profissional e intervalo de datas.
- **Agenda da semana**: visualização dos horários agendados para os próximos sete dias.

---

## 🏗️ Arquitetura do Sistema

O projeto organiza a aplicação em módulos orientados a objetos:

1. **`models/`**: entidades do domínio, como cliente, profissional, serviço, horário, atendimento e item de atendimento.
2. **`dao_sql/`**: acesso e persistência dos dados em tabelas SQLite.
3. **`service.py`**: regras de negócio, autenticação, agendamento, relatórios e operações de atendimento.
4. **`templates/`**: telas da aplicação desenvolvidas com Streamlit.
5. **`index.py`**: ponto de entrada e navegação entre as telas de acordo com o perfil.

O diretório `dao_json/` contém implementações de persistência em JSON, mas a aplicação principal importa e utiliza os DAOs de `dao_sql/`.

---

## 🛠️ Tecnologias Utilizadas

- **[Python 3.x](https://www.python.org/)**
- **[Streamlit](https://streamlit.io/)** - Interface de usuário web
- **[Pandas](https://pandas.pydata.org/)** - Exibição de dados tabulares
- **SQLite** - Persistência local no arquivo `agenda.db` (via biblioteca padrão `sqlite3`)

---

## 💻 Como Executar o Projeto

### Pré-requisitos
- Python 3.12 ou superior instalado.
- Git instalado.

### Passo a Passo

1. **Clonar o repositório e entrar na pasta:**
   ```bash
   git clone https://github.com/imbreustedt/Projeto_POO.git
   cd Projeto_POO
   ```

2. **Criar e ativar um ambiente virtual (recomendado):**
   ```bash
   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate

   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Instalar as dependências:**
   ```bash
   python -m pip install streamlit pandas
   ```

4. **Criar as tabelas do banco SQLite:**
   ```bash
   python dao_sql/database.py
   ```
   O banco `agenda.db` será criado na pasta atual caso ainda não exista.

5. **Executar a aplicação a partir da pasta do projeto:**
   ```bash
   streamlit run index.py
   ```

6. **Acessar a interface:**
   Abra seu navegador no endereço: `http://localhost:8501`.

O arquivo `agenda.db` contém os dados locais do sistema. Preserve-o se quiser manter os cadastros e atendimentos entre execuções.

---

## 📁 Estrutura de Arquivos

```text
.
├── index.py                    # Entrada e navegação da aplicação
├── service.py                  # Regras de negócio
├── agenda.db                   # Banco de dados SQLite (criado na inicialização)
├── models/                     # Entidades do domínio
├── dao_sql/                    # DAOs usados pela aplicação e criação do banco
├── dao_json/                   # Implementações JSON legadas
└── templates/                  # Telas Streamlit por funcionalidade e perfil
```

---

## 🔑 Acesso Padrão (Administrador)

Ao iniciar a aplicação, a conta de Administrador é criada automaticamente caso ainda não exista:

- **E-mail / Usuário:** `admin`
- **Senha:** `1234`

Altere a senha inicial pelo menu **Alterar Senha**.

---

## 👤 Autor

Desenvolvido por **[imbreustedt](https://github.com/imbreustedt)** e **[VitalCode7](https://github.com/VitalCode7)** durante o curso de INFOWEB/2026.