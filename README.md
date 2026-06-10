# 📋 Automação de Parametrização de Máquinas

Sistema desktop desenvolvido em Python para automatizar o preenchimento e a organização de planilhas de parametrização de máquinas sem a necessidade de acessar diretamente o Google Sheets.

A aplicação fornece uma interface gráfica simples e intuitiva, permitindo que os operadores realizem cadastros rapidamente, enquanto os dados são enviados automaticamente para uma planilha centralizada.

---

## 🚀 Sobre o Projeto

Durante o processo de parametrização de máquinas, era necessário abrir uma planilha do Google Sheets e preencher diversas informações manualmente.

Este sistema foi criado para simplificar esse fluxo, fornecendo uma interface desktop onde o usuário apenas preenche os campos necessários e o aplicativo se encarrega de registrar as informações na planilha automaticamente.

### Benefícios

- Elimina a necessidade de abrir o Google Sheets.
- Reduz erros de preenchimento.
- Padroniza os registros.
- Aumenta a produtividade da equipe.
- Interface simples e fácil de utilizar.

---

## 🖥️ Interface

O sistema possui uma interface desenvolvida com CustomTkinter, oferecendo uma aparência moderna e amigável para o usuário.

Campos disponíveis:

- Nome
- Convênio
- Ativação
- Senha
- TeamViewer
- ID Bit
- Senha Bit
- AR Selecionada

---

## ⚙️ Tecnologias Utilizadas

### Linguagem

- Python 3

### Bibliotecas

- gspread
- tkinter
- customtkinter
- os
- sys

```python
import gspread
import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter
import os
import sys
