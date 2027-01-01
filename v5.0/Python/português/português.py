print (60 * "-")
choice = input("Escolha: \n 1 - Converter todas as unidades \n 2 - Converter uma unidade \n 3 - Abrir interface gráfica \n" + 60 * '-' + "\n> ")

if choice == "1":
    # Carregar o arquivo de idioma correspondente
    from . import todaunidade
    pass
elif choice == "2":
    # Carregar o arquivo de idioma correspondente
    from . import umaunidade
    pass
elif choice == "3":
    # Carregar o arquivo de idioma correspondente
    from . import gui
    pass
else:
    print("Opção inválida.")
    exit(1)