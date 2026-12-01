#!/bin/bash
# Conversor de Unidades em Shell Script

LANG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Escolher
OPTION=$(whiptail --title "Elija el opción" --menu "Seleccione una opción" 15 80 3 \
"1" "Toda unidad" \
"2" "Una unidad"  3>&1 1>&2 2>&3)

# Carregar o arquivo
case $OPTION in
    1)
        source "$LANG_DIR/todaunidad.sh"
        ;;
    2)
        source "$LANG_DIR/unaunidad.sh"
        ;;
    *)
        echo "Opción inválida."
        exit 1
        ;;
esac