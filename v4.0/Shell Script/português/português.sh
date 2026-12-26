#!/bin/bash
# Conversor de Unidades em Shell Script

LANG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Escolher
OPTION=$(whiptail --title "Escolha uma opção" --menu "Selecione uma opção" 15 80 3 \
"1" "Toda unidade" \
"2" "Uma unidade"  3>&1 1>&2 2>&3)

# Carregar o arquivo
case $OPTION in
    1)
        source "$LANG_DIR/todaunidade.sh"
        ;;
    2)
        source "$LANG_DIR/umaunidade.sh"
        ;;
    *)
        echo "Opção inválida."
        exit 1
        ;;
esac
