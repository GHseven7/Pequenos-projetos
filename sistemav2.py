print("Seja bem vindo ao cadastro de pessoas v1")

usuarios=[]

while True:
    print("\nMenu")
    print("1 - Iniciar cadastro")
    print("2 - Lista de usuarios")
    print("3 - Procurar")
    print("4 - Sair")
    opcao = input("Digite: ").strip().lower() #.strip().lower() serve para padronizar a escrita para o codigo entende maiuscula ou minuscula

    if opcao == "1":
        usuario = {}
        usuario["nome"] = input("Digite seu nome: ").strip().lower()
        usuario["idade"] = input("Digite sua idade: ").strip().lower()
        usuario["genero"] = input("Digite seu genero: ").strip().lower()

        usuarios.append(usuario)
    elif opcao=="2":
        if len(usuarios) == 0:
            print("Nenhum usuario cadastrado")
        else:
            print("usuarios cadastrados ")
            for u in usuarios:
                print(
                "Nome:", u["nome"],
                "| Idade:", u["idade"],
                "| Gênero:", u["genero"]
                    ) 
    elif opcao=="3":
        procura=(input("Digite o nome que procura :")).strip().lower()
        encontrado= False
        for u in usuarios:
            if u["nome"]== procura:
                print("Nome",u["nome"],"|Idade:",u["idade"],"|Genero:",u["genero"])

                encontrado= True
                break
        if not encontrado:
            print ("Usuario nao encontrado ")
            




    elif opcao == "4":
        print("Encerrando")
        break

    else:
        print("Opcao invalida")
        
