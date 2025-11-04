# 🧩 Pokédex Flask

Uma Pokédex simples desenvolvida com **Python (Flask)** e a **PokéAPI**, exibindo cartas de Pokémon com seus nomes e imagens oficiais.  
O projeto consome dados em tempo real da API e renderiza as informações de forma dinâmica em uma página web estilizada com CSS.

---

## 🚀 Funcionalidades

- Exibe uma lista de **19 Pokémons** com nome e imagem.  
- Consome dados diretamente da [PokéAPI](https://pokeapi.co/).  
- Layout responsivo e interativo, com animação nos cards ao passar o mouse.  
- Estrutura organizada com Flask e templates HTML.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Flask**
- **Requests**
- **HTML5**
- **CSS3**

---

## 📂 Estrutura de Pastas

pokedex/
│
├── app.py # Código principal do Flask
├── templates/
│ └── index.html # Template HTML da página
├── static/
│ └── style.css # Estilos da Pokédex
└── README.md # Documentação do projeto

---

## ⚙️ Como Executar o Projeto

### 1️⃣ Instale o Flask e Requests:
```bash
pip install flask requests
```
2️⃣ Execute o servidor Flask:
```
python app.py
```
3️⃣ Acesse no navegador:
```
http://127.0.0.1:5000/
