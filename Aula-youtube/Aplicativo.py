import customtkinter as ctk
# Configuração da aparencia 
ctk.set_appearance_mode("dark")

# Criação das funções de funcionalidades
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    if usuario == "fernando" and senha == "123":
        resutado_login.configure(text="Login feito com sucesso!",text_color="green")
    else:
        resutado_login.configure(text="Login incorreto",text_color="red")    
        
#verificar se o usuario e Fernando e a senha e 123

# Criação da janela principal 
app = ctk.CTk()
app.title("Sistema de Login - By Fernando")
app.geometry("300x300")


# Adicionar os campos
#Label 
label_usuario = ctk.CTkLabel(app,text="Usuário")
label_usuario.pack(pady=10)
# Entry 
campo_usuario = ctk.CTkEntry(app,placeholder_text="Digite seu usuário")
campo_usuario.pack(pady=10)
#Label
label_usuario = ctk.CTkLabel(app,text="Senha:")
label_usuario.pack(pady=10)
# Entry 
campo_senha = ctk.CTkEntry(app,placeholder_text="Digite sua Senha",show="*")
campo_senha.pack(pady=10)
# button
botao_login = ctk.CTkButton(app,text="Login",command=validar_login)
botao_login.pack(pady=10)
# criar um campo de msg 
resutado_login = ctk.CTkLabel(app,text="")
resutado_login.pack(pady=10)





 
# Inicia loop da aplicação

app.mainloop()