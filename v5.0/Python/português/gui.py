import subprocess

repetir="Sim"
while (repetir=="Sim"):
    print('Escolhas:\n 1 - Área\n 2 - Capacidade\n 3 - Comprimento\n 4 - Peso\n 5 - Temperatura\n 6 - Velocidade')
    x = input('Por favor digite um número: ')

    match x:
        case "1":
            subprocess.run(["java", "-jar", "UnidadesDeArea.jar"])
        case "2":
            print('Aguarde o desenvolvimento...')
        case "3":
            print('Aguarde o desenvolvimento...')
        case "4":
            print('Aguarde o desenvolvimento...')
        case "5":
            subprocess.run(["java", "-jar", "UnidadesDeTemperatura.jar"])
        case "6":
            subprocess.run(["java", "-jar", "UnidadesDeVelocidade.jar"])
        case _:
            print('Tivemos um problema com os tipos de dados que você digitou!')
    print('Você deseja realizar mais uma pesquisa?')
    repetir = input('Digite [Sim] para realizar, caso contrário a nova pesquisa não será realizada\n> ')
print ('A CATEC agradece a sua pesquisa!')