import customtkinter as ctk

ctk.set_appearance_mode("light")
gitctk.set_default_color_theme("green")

# validar login
def validar_login():
    Usuário = entry_usuario.get()
    Senha = entry_senha.get()
    
    if Usuário == "admin" and Senha == "123":
        mensagem.configure(text="Login realizado com sucesso!", text_color="#09D809")
    else:
        mensagem.configure(text="Usuário ou senha inválidos!", text_color="#FF0000") 

# janela principal
app = ctk.CTk()
app.geometry("400x350")
app.title("Sistema de Login - Desafio Final")

# titulo
titulo = ctk.CTkLabel(app, text="Bem-vindo", font=ctk.CTkFont(size=30, weight="bold"))
titulo.pack(pady=(40, 20))

# Usuário
entry_usuario = ctk.CTkEntry(app, placeholder_text="Usuário", width=250)
entry_usuario.pack(pady=10)
entry_senha = ctk.CTkEntry(app, placeholder_text="Senha", show="*", width=250)
entry_senha.pack(pady=10)

# Botão Validar
botao_validar = ctk.CTkButton (app, text="Entrar", command=validar_login, width=250)
botao_validar.pack(pady=20)

mensagem = ctk.CTkLabel(app, text="", font=ctk.CTkFont(size=15, weight="bold"))
mensagem.pack(pady=10)

app.mainloop()
