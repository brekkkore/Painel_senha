from tkinter import * 
from tkinter import messagebox 
# Janela principal (cliente)

cliente = Tk()
cliente.title("Solicitar senha")
cliente.geometry("300x250")
cliente.configure(bg= "lightgreen")

# Variaveis compartilhadas 
contador = 1 
fila = []
senha_atual = StringVar()
senha_atual.set("---")

admin = Toplevel(cliente)
admin.title("Adiministrador")
admin.geometry("300x500")
admin.configure(bg="lightgreen")

Label(admin, text="Fila de Senhas", font=("Arial, 14")).pack(pady=10)
Lista_admin = Listbox(admin, width=20, height=10)
Lista_admin.pack(pady=10)

painel = Toplevel(cliente)
painel.title("painel de senha")
painel.geometry("400x300")
painel.configure(bg="lightgreen")

Label(painel, text= "Senha Atual", font=("Arial", 14 )).pack(pady=20)
Label(
    painel, 
    textvariable=senha_atual,
    font=("Arial", 40 ),
    fg="red"
).pack(pady=20)

def solicitar_senha():
    global contador 

    senha = f"A{contador:03}"
    fila.append(senha)
    Lista_admin.insert(END, senha)
    messagebox.showinfo("Senha gerada", f"Sua senha é {senha}")


    contador += 1
    

 


def chamar_senha():
    if len(fila) == 0:
        messagebox.showwarning("Aviso", "Fila vazia!")
    else:
        senha = fila.pop(0)
        Lista_admin.delete(0)
        senha_atual.set(senha)

Label(cliente, text="Retirar senha", font=("Arial", 16)).pack(pady=20)
  
Button(
   cliente, 
   text="Gerar senha", 
   width=20,
   command=solicitar_senha
   ).pack(pady=10)

Button( 
   admin, 
   text="Chamar proxima", 
   width=20, 
   command=chamar_senha
  ).pack(pady=10)
         







cliente. mainloop()