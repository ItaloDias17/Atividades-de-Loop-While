#2. Crie um programa que peça uma senha ao usuário e só termine quando a senha correta "python123" for digitada.
senha_correta = "python123" 
while True:  
    senha = input("Digite a senha do usuário: ")  
    if senha == senha_correta: 
        print("Acesso liberado. Seja bem-vindo!")
        break  
    else:
        print("Usuário ou senha incorretos, tente outra vez.")
