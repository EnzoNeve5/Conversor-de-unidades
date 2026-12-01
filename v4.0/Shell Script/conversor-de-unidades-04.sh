#!/bin/bash
# Conversor de Unidades em Shell Script

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Escolher entre português, inglês ou espanhol usando whiptail
LANGUAGE=$(whiptail --title "Escolha o idioma | Choose the language | Elija el idioma" --menu "Selecione uma opção | Select an option | Seleccione una opción" 15 80 3 \
"1" "Português | Portuguese | Portugués" \
"2" "Inglês | English | Inglés" \
"3" "Espanhol | Spanish | Español" 3>&1 1>&2 2>&3)

# Carregar o arquivo de idioma correspondente
case $LANGUAGE in
    1)
        source "$SCRIPT_DIR/português/português.sh"
        ;;
    2)
        source "$SCRIPT_DIR/english/english.sh"
        ;;
    3)
        source "$SCRIPT_DIR/español/español.sh"
        ;;
    *)
        echo "Opção inválida. | Invalid option. | Opción inválida."
        exit 1
        ;;
esac
