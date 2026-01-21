print("Calculadora 3.0")
def soma(x,y):
    return  x + y
def subtracao(x,y):
    return  x - y
def multiplicacao(x,y):
    return  x * y
def divisao(x,y):
    if y == 0:
        print("não e possivel dividir por 0")
        return None
    
    return  x / y

while True:
    print("\nMenu")
    print("1- Soma")
    print("2- Subtração")
    print("3- Multiplicação")
    print("4- Divisão")
    print("0.Sair")
    opcao= input("Digite a opção:")
      
    if opcao == "0":
        print("encerrando")
        break
    elif opcao not in ("1","2","3","4"):
        print("Operação invalida")
        continue
    try :
        x=float(input("Digite um numero:"))
        y=float(input("Digite um numero:"))
        
    except ValueError:
        print("Digite apenas numeros ")
        continue
    if opcao == "1":
        resultado =soma(x,y)

    elif opcao == "2":
        resultado =subtracao(x,y)
    elif opcao == "3":
        resultado =multiplicacao(x,y)
    elif opcao == "4":
        resultado =divisao(x,y)
    
    print(f"Seu resultado e :{resultado}",)

    print("1. continue.")
    print("2. Sair. ")
    z=input("Digite:")
    if z=="1":
        continue
    elif z=="2":
        print("Ate a proxima!")
        break

    
    
    

   

