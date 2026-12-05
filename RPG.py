print("-" * 24)
print("| .: RPG :. |")
print("-" * 24)

nome = input("Digite o nome do seu personagem: ")
classe_personagem = ""
def perso():
    print("Escolha sua classe:")
    
    while (True):
        print("1 - Guerreiro(a)")     
        print("2 - Mago(a)")
        print("3 - Curandeiro(a)")
        print("4 - ladino(a)")
        print("9 - Sair")
op_personagens = int(input("Digite a opção desejada: "))
match op_personagens: 
        case 1:
          classe_personagem = "Guerreiro(a)"
          print(f"Você escolheu a classe {classe_personagem}")
        case 2:
          classe_personagem = "Mago(a)"
          print(f"Você escolheu a classe {classe_personagem}")