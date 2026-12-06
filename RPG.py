print("-" * 24)
print("| .: RPG :. |")
print("-" * 24)

nome = input("Digite o nome do seu personagem: ")
classe_personagem = ""


def perso():  # função para escolher a classe do personagem
    global classe_personagem

    print("Escolha sua classe:")

    while True:  # repetir a escolha até que seja escolhida uma opção válida
        print("1 - Guerreiro(a)")
        print("2 - Mago(a)")
        print("3 - Curandeiro(a)")
        print("4 - Ladino(a)")
        print("5 - Exibir informações do personagem")
        print("6 - Sair")
        op_personagens = int(input("Digite a opção desejada: "))
        match op_personagens:
            case 1:
                classe_personagem = "Guerreiro(a)"
                print(f"Você escolheu a classe {classe_personagem}")
            case 2:
                classe_personagem = "Mago(a)"
                print(f"Você escolheu a classe {classe_personagem}")
            case 3:
                classe_personagem = "Curandeiro(a)"
                print(f"Você escolheu a classe {classe_personagem}")
            case 4:
                classe_personagem = "Ladino(a)"
                print(f"Você escolheu a classe {classe_personagem}")
            case 5:
                print(f"Nome: {nome}")
                print(f"Classe: {classe_personagem}")
            case 6:
                print("Saindo do jogo...")
                break
            case _:
                print("Opção inválida.")
perso()

def guilda():
    print("Escolha sua Guilda: ")
    print("1 - Tempest Dragons")
    print("2 - Shadows of the Night")
    print("3 - Heroes of the Realm") 
    print("4 - Guardians of the Light")  
    print("5 - Sair") 
      
          