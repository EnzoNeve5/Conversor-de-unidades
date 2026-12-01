#!/bin/bash
# Conversor de Unidades em Shell Script

LANG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Escolher
OPTION=$(whiptail --title "Choose the option" --menu "Select an option" 15 80 3 \
"1" "Every unit" \
"2" "One unit"  3>&1 1>&2 2>&3)

# Carregar o arquivo
case $OPTION in
    1)
        source "$LANG_DIR/everyunit.sh"
        ;;
    2)
        source "$LANG_DIR/oneunit.sh"
        ;;
    *)
        echo "Invalid option."
        exit 1
        ;;
esac