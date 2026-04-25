# 📚 Projeto: História da Inteligência Artificial

Este projeto é uma aplicação web com **backend em Django** e **frontend em Vue.js**, criada com o objetivo de servir como uma **vitrine interativa da evolução da Inteligência Artificial**, desde os primeiros conceitos com Alan Turing até os modelos modernos como IA Generativa e LLMs.

---

## 🧠 Sobre o Projeto

A proposta do sistema é apresentar, de forma organizada e acessível:

* A origem da computação e da IA
* Contribuições de grandes nomes (como Alan Turing)
* Marcos históricos importantes
* Evolução até tecnologias atuais (Machine Learning, Deep Learning, LLMs)

---

## 🏗️ Estrutura do Projeto

```
/projeto
  ├── backend/
  └── frontend/
```

---

## ⚙️ Tecnologias Utilizadas

### Backend

* Python
* Django >= 4.2,<5.0
* Django REST Framework
* django-cors-headers

### Frontend

* Vue.js
* Axios

---

## 🚀 Como Rodar o Projeto

### 🔧 Backend (Django)

1. Acesse a pasta:

```
cd backend
```

2. Crie o ambiente virtual:

```
python -m venv venv
```

3. Ative o ambiente virtual:

* **Windows:**

```
venv\Scripts\activate
```

* **Linux/Mac:**

```
source venv/bin/activate
```

4. Instale as dependências:

```
pip install -r requirements.txt
```

5. Execute as migrations:

```
python manage.py migrate
```

6. Inicie o servidor:

```
python manage.py runserver
```

---

### 💻 Frontend (Vue)

1. Acesse a pasta:

```
cd frontend
```

2. Instale as dependências:

> ⚠️ Certifique-se de ter o **Node.js** instalado fora do VS Code

```
npm install
```

3. Caso necessário, instale o Axios:

```
npm install axios
```

4. Inicie o servidor:

```
npm run dev
```

---

## 🌐 Acessando o Projeto

Após iniciar o frontend, o terminal irá mostrar um endereço, geralmente:

```
http://localhost:5173/
```

👉 Basta acessar esse link no navegador.

---

## 📦 Carregar Dados Iniciais

O projeto possui um comando customizado do Django para popular o banco de dados com informações iniciais.

### ▶️ Executar o comando:

```
python manage.py load_data
```

### ⚠️ Atenção:

* Este comando **apaga todos os dados existentes** antes de inserir novos
* Certifique-se de que o arquivo abaixo existe:

```
backend/data/sources.json
```

---

## 📝 Observações

* O backend roda por padrão em `http://127.0.0.1:8000`
* O frontend consome a API do backend via Axios
* Certifique-se de que ambos estão rodando simultaneamente

---

## 📌 Objetivo

Este projeto foi desenvolvido com fins educacionais, com foco em:

* Aprender integração entre **Django + Vue**
* Explorar conceitos históricos da IA
* Praticar construção de APIs REST

---
