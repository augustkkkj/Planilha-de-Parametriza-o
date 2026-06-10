import gspread
import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter
import os
import sys

def obter_caminho_recurso(caminho_relativo):
    """ Retorna o caminho absoluto para o recurso, funcionando em desenvolvimento e no PyInstaller """
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, caminho_relativo)
    return os.path.join(os.path.abspath("."), caminho_relativo)

janela = customtkinter.CTk()
fg_color="#170833"
janela.title("Automação de Cadastro")
janela.geometry("412x765") 
janela.configure(fg_color=fg_color)

def submeter_dados():
    nome = campo_nome.get()
    convenio = campo_convenio.get()
    ativacao = campo_ativacao.get()
    senha = campo_senha.get()
    teamviwer = campo_teamviwer.get()
    idbit = campo_idbit.get()
    senha_bit = campo_senha_bit.get()
    ar_selecionada = campo_ar.get()

    nova_linha_planilha = [nome, 
                           convenio, 
                           ativacao, 
                           senha, 
                           teamviwer, 
                           idbit, 
                           senha_bit]
    
    if nome == '' or convenio == '' or ativacao == '' or senha == '' or teamviwer == '' or idbit == '' or senha_bit == '' or ar_selecionada == '':
        messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
        return
    else:
         messagebox.showinfo("Sucesso", "Parceiro cadastrado com sucesso!")
    
    caminho_json = obter_caminho_recurso('credenciais.json')
    gc = gspread.service_account(filename=caminho_json)
    planilha = gc.open("PLANILHA PARAMETRIZAÇÃO")
    aba = planilha.worksheet(ar_selecionada)
    proxima_linha = len(aba.col_values(2)) + 1

    intervalo = f"B{proxima_linha}:H{proxima_linha}"
    aba.update(range_name=intervalo, values=[nova_linha_planilha])



rotulo_nome = customtkinter.CTkLabel(janela, text="Nome do AGR (Completo):", font=("Poppins", 12))
rotulo_nome.pack(pady=5)
campo_nome = customtkinter.CTkEntry(janela, width=350)
campo_nome.pack(pady=5)

rotulo_convenio = customtkinter.CTkLabel(janela, text="Conveniado:", font=("Poppins", 12))
rotulo_convenio.pack(pady=5)
campo_convenio = customtkinter.CTkEntry(janela, width=350)
campo_convenio.pack(pady=5)

rotulo_ativacao = customtkinter.CTkLabel(janela, text='Ativação do Windows:', font=("Poppins", 12))
rotulo_ativacao.pack(pady=5)
opcoes_ativacao = ['Sim', 'Não']
campo_ativacao = customtkinter.CTkComboBox(janela, width=350, values=opcoes_ativacao, state='readonly')
campo_ativacao.pack(pady=5)

rotulo_senha = customtkinter.CTkLabel(janela, text='Senha do Administrador:', font=("Poppins", 12))
rotulo_senha.pack(pady=5)
campo_senha = customtkinter.CTkEntry(janela, width=350)
campo_senha.pack(pady=5)

rotulo_teamviwer = customtkinter.CTkLabel(janela, text='ID do TeamViewer/AnyDesk:', font=("Poppins", 12))
rotulo_teamviwer.pack(pady=5)
campo_teamviwer = customtkinter.CTkEntry(janela, width=350)
campo_teamviwer.pack(pady=5)

rotulo_idbit = customtkinter.CTkLabel(janela, text='ID do BitLocker:', font=("Poppins", 12))
rotulo_idbit.pack(pady=5)
campo_idbit = customtkinter.CTkEntry(janela, width=350)
campo_idbit.pack(pady=5)

rotulo_senha_bit = customtkinter.CTkLabel(janela, text='Senha do BitLocker:', font=("Poppins", 12))
rotulo_senha_bit.pack(pady=5)
campo_senha_bit = customtkinter.CTkEntry(janela, width=350)
campo_senha_bit.pack(pady=5)


rotulo = customtkinter.CTkLabel(janela, text='Selecione a AR do parceiro:', font=("Poppins", 12))
rotulo.pack(pady=5)

opcoes_ar = ['AR DIRETA', 'AR FAST', 'AR VIRTUS', 'AR CIG', 'AR PRIMUS']

campo_ar = customtkinter.CTkComboBox(janela, width=350, values=opcoes_ar, state='readonly')
campo_ar.pack(pady=5)

btn_cadastrar = customtkinter.CTkButton(janela, text="Cadastrar Parceiro", command=submeter_dados, corner_radius=50, fg_color='#7E64FF', hover_color='#5A3AFF', font=("Poppins", 12))
btn_cadastrar.pack(pady=10)

copyright = customtkinter.CTkLabel(janela, text="Desenvolvido por: Otávio Augusto - Analsta de Suporte", font=("Poppins", 9, 'bold'))
copyright.pack(pady=0)
empresa = customtkinter.CTkLabel(janela, text="Empresa: QualityCert", font=("Poppins", 9))
empresa.pack(pady=0)







janela.mainloop()



