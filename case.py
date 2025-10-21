
opc=0

while True:
    print("1 - Para receber um bom dia")
    print("2 - Para receber um boa tarde")
    print("3 - Para receber um boa noite")
    print("4 - Para sair")
    opc = int(input("Introduza a opção: "))

    match opc:
        case 1:
            print("Bom dia")
        case 2:
            print("Boa tarde")
        case 3:
            print("Boa noite")
        case 4:
            print("Adeus")
            break







