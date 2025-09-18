def saudacao_personalizada():
    nome = str(input("Digite o seu nome: "))
    idade = int(input("Digite a sua idade: "))
    altura = float(input("Digite a sua altura: "))


    print("\n---")
    print(f"Olá, {nome}! É um prazer te conhecer. ")
    print(f"Você tem {idade} de idade e tem {altura:.2f} de altura")
    print("---")
    
saudacao_personalizada()