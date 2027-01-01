#!/bin/bash
# Conversor de Unidades em Shell Script
# Autor: Exemplo
# Compatível com bash >= 4

# Mostrar tela de boas-vindas usando whiptail
whiptail --title "Conversor de Unidades - CATEC" --msgbox "Bienvenido." --fb 10 80

set -u

calc() {
    awk -v n="$1" 'BEGIN {
        val = '"$2"'
        if (val == int(val)) {
            printf "%.0f\n", val
        } else {
            printf "%.10g\n", val
        }
    }'
}

mostrar_menu() {
    echo "=============================="
    echo "   Conversor de Unidades"
    echo "=============================="
    echo "1) Área"
    echo "2) Capacidad"
    echo "3) Longitud"
    echo "4) Masa"
    echo "5) Temperatura"
    echo "6) Velocidad"
    echo "=============================="
}

repetir="Si"

while [ "$repetir" = "Si" ]; do
    mostrar_menu
    read -r -p 'Por favor ingrese un número: ' x

    case "$x" in
        1)
            read -r -p 'Ingrese un valor en m²: ' n1
            printf '\nOpciones de conversión:\n'
            printf '\n 1- m² - MEDIDAS MÉTRICAS \n 2- dm² - MEDIDAS MÉTRICAS \n 3- cm² - MEDIDAS MÉTRICAS \n 4- mm² - MEDIDAS MÉTRICAS \n 5- b - MEDIDAS MÉTRICAS \n 6- km² - MEDIDAS MÉTRICAS \n 7- hectárea - MEDIDAS MÉTRICAS \n 8- decare - MEDIDAS MÉTRICAS \n 9- a - MEDIDAS MÉTRICAS\n'
            printf '\n 10- township - EEUU Y INGLATERRA \n 11- milla cuadrada - EEUU Y INGLATERRA \n 12- homestead - EEUU Y INGLATERRA \n 13- acre - EEUU Y INGLATERRA \n 14- rood - EEUU Y INGLATERRA \n 15- rod cuadrada - EEUU Y INGLATERRA \n 16- perch - EEUU Y INGLATERRA \n 17- yd² - EEUU Y INGLATERRA \n 18- ft² - EEUU Y INGLATERRA \n 19- in² - EEUU Y INGLATERRA \n 20- th² - EEUU Y INGLATERRA\n'
            printf '\n 21- shaku - JAPÓN \n 22- go - JAPÓN \n 23- jo - JAPÓN \n 24- tsubo - JAPÓN \n 25- bu - JAPÓN \n 26- se - JAPÓN \n 27- tan - JAPÓN \n 28- cho - JAPÓN\n'
            printf '\n 29- qing - CHINA 1915#1930 \n 30- mu - CHINA 1915#1930 \n 31- fen - CHINA 1915#1930 \n 32- fang zhang - CHINA 1915#1930 \n 33- li - CHINA 1915#1930 \n 34- hao - CHINA 1915#1930 \n 35- fang chi - CHINA 1915#1930 \n 36- fang cun - CHINA 1915#1930\n'
            printf '\n 37- qing - CHINA 1930#HOY \n 38- mu - CHINA 1930#HOY \n 39- fen - CHINA 1930#HOY \n 40- fang zhang - CHINA 1930#HOY \n 41- li - CHINA 1930#HOY \n 42- hao - CHINA 1930#HOY \n 43- fang chi - CHINA 1930#HOY \n 44- fang cun - CHINA 1930#HOY\n'
            printf '\n 45- rai - TAILÂNDIA \n 46- ngan - TAILÂNDIA \n 47- tarang wah - TAILÂNDIA\n'
            printf '\n 48- plethron - GRECIA \n 49- aroura - GRECIA \n 50- hektos - GRECIA \n 51- hēmiektos - GRECIA \n 52- dodecaorgion - GRECIA \n 53- decaorgion - GRECIA \n 54- akaina - GRECIA \n 55- hexapodēs o orgya - GRECIA \n 56- bema o diploum - GRECIA \n 57- pous - GRECIA\n'
            printf '\n 58- saltus - ROMA \n 59- centurium - ROMA \n 60- geredium - ROMA \n 61- uger - ROMA \n 62- akt cuadrado - ROMA \n 63- klima - ROMA \n 64- akt cuadrado pequeño - ROMA \n 65- decimpeda cuadrada - ROMA \n 66- ped cuadrado común - ROMA \n 67- ped cuadrado legal - ROMA\n'
            printf '\n 68- arpent - FRANCÉS ANTIGUO \n 69- perche - FRANCÉS ANTIGUO \n 70- toise cuadrada - FRANCÉS ANTIGUO \n 71- pied - FRANCÉS ANTIGUO \n 72- pouce - FRANCÉS ANTIGUO\n'
            printf '\n 73- legua - ESPAÑA ANTIGUA \n 74- labor - ESPAÑA ANTIGUA \n 75- caballería - ESPAÑA ANTIGUA \n 76- yugada - ESPAÑA ANTIGUA \n 77- fanegada - ESPAÑA ANTIGUA \n 78- aranzada - ESPAÑA ANTIGUA \n 79- cuerda de Puerto Rico - ESPAÑA ANTIGUA \n 80- celemin - ESPAÑA ANTIGUA \n 81- cuartillo - ESPAÑA ANTIGUA \n 82- estadal quadrado - ESPAÑA ANTIGUA \n 83- vara quadrada - ESPAÑA ANTIGUA \n 84- pie cuadrado - ESPAÑA ANTIGUA\n'
            printf '\n 85- braça quadrada - PORTUGAL ANTIGUO \n 86- vara quadrada - PORTUGAL ANTIGUO \n 87- palmo quadrado - PORTUGAL ANTIGUO \n 88- polegada quadrada - PORTUGAL ANTIGUO\n'
            printf '\n 89- desyatina país - RUSIA ANTIGUA \n 90- desyatina fazendeiros - RUSIA ANTIGUA \n 91- verst cuadrado - RUSIA ANTIGUA \n 92- arshin cuadrado - RUSIA ANTIGUA \n 93- pie cuadrado - RUSIA ANTIGUA\n'
            printf '\n 94- dulum (дулум) de Bosnia, Herzegovina y Serbia - AÚN EN USO \n 95- dynym o dylym de Albania - AÚN EN USO \n 96- donum de Chipre - AÚN EN USO \n 97- skales (σκάλες) de Chipre - AÚN EN USO \n 98- estrema griega - AÚN EN USO \n 99- estrema turca de Grecia - AÚN EN USO \n 100- duna de Irak - AÚN EN USO \n 101- dunam (dönüm, دونم) de Turquía, Siria, Israel, Palestina, Jordania y Líbano - AÚN EN USO \n 102- dunam (dönüm, دونم), antigua unidad de medida (anterior a 1928) de Turquía, Siria, Israel, Palestina, Jordania y Líbano - AÚN EN USO \n 103- feddan (فدّان) de Egipto, Sudán, Siria y Omán - AÚN EN USO \n 104- kirat (قيراط) de Egipto - AÚN EN USO \n 105- manzana de Argentina - AÚN EN USO \n 106- manzana de Belize - AÚN EN USO \n 107- manzana de Costa Rica - AÚN EN USO \n 108- manzana de Guatemala - AÚN EN USO \n 109- manzana de Honduras - AÚN EN USO \n 110- manzana de Nicaragua - AÚN EN USO \n 111- cuadra de Argentina - AÚN EN USO \n 112- cuadra de Chile - AÚN EN USO \n 113- cuadra de Ecuador - AÚN EN USO \n 114- cuadra de Paraguay - AÚN EN USO \n 115- cuadra de Perú - AÚN EN USO \n 116- cuadra de Uruguay - AÚN EN USO \n 117- vara cuadrada de Panamá y Colombia - AÚN EN USO \n 118- vara cuadrada de Chile, Costa Rica, República Dominicana, Ecuador, El Salvador, Guatemala, Honduras, México, Nicaragua, Perú, San Tomé y Príncipe, Venezuela - AÚN EN USO \n 119- vara cuadrada de Cuba - AÚN EN USO \n 120- vara cuadrada de Argentina, Paraguay, Uruguay - AÚN EN USO \n 121- vara cuadrada de Brasil - AÚN EN USO\n'
            printf '\n 122- polegada circular - CALIBRE DE LOS CABLES \n 123- kcmil, MCM - CALIBRE DE LOS CABLES \n 124- cmil - CALIBRE DE LOS CABLES\n'
            printf '\n 125- L² - NATURALES\n'

            read -r -p $'\n¿A qué unidad quieres convertir los m²? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                1)   printf '%s m²\n' "$(calc "$n1" "n")" ;;
                2)   printf '%s dm²\n' "$(calc "$n1" "n * 100")" ;;
                3)   printf '%s cm²\n' "$(calc "$n1" "n * 10000")" ;;
                4)   printf '%s mm²\n' "$(calc "$n1" "n * 1000000")" ;;
                5)   printf '%s b\n' "$(calc "$n1" "n * 1e28")" ;;
                6)   printf '%s km²\n' "$(calc "$n1" "n / 1000000")" ;;
                7)   printf '%s hectárea\n' "$(calc "$n1" "n / 10000")" ;;
                8)   printf '%s decare\n' "$(calc "$n1" "n / 1000")" ;;
                9)   printf '%s a\n' "$(calc "$n1" "n / 100")" ;;
                10)  printf '%s township\n' "$(calc "$n1" "n * 1073 / 100000000000")" ;;
                11)  printf '%s milla cuadrada\n' "$(calc "$n1" "n * 3861 / 10000000000")" ;;
                12)  printf '%s homestead\n' "$(calc "$n1" "n * 1544 / 1000000000")" ;;
                13)  printf '%s acre\n' "$(calc "$n1" "n * 2471 / 10000000")" ;;
                14)  printf '%s rood\n' "$(calc "$n1" "n * 9884 / 10000000")" ;;
                15)  printf '%s rod cuadrada\n' "$(calc "$n1" "n * 3954 / 100000")" ;;
                16)  printf '%s perch\n' "$(calc "$n1" "n * 3954 / 100000")" ;;
                17)  printf '%s yd²\n' "$(calc "$n1" "n * 1196 / 1000")" ;;
                18)  printf '%s ft²\n' "$(calc "$n1" "n * 1076 / 100")" ;;
                19)  printf '%s in²\n' "$(calc "$n1" "n * 1550")" ;;
                20)  printf '%s th²\n' "$(calc "$n1" "n * 1550003100")" ;;
                21)  printf '%s shaku\n' "$(calc "$n1" "n * 3025 / 100")" ;;
                22)  printf '%s go\n' "$(calc "$n1" "n * 3025 / 1000")" ;;
                23)  printf '%s jo\n' "$(calc "$n1" "n * 605 / 1000")" ;;
                24)  printf '%s tsubo\n' "$(calc "$n1" "n * 3025 / 10000")" ;;
                25)  printf '%s bu\n' "$(calc "$n1" "n * 3025 / 10000")" ;;
                26)  printf '%s se\n' "$(calc "$n1" "n * 1008 / 100000")" ;;
                27)  printf '%s tan\n' "$(calc "$n1" "n * 1008 / 1000000")" ;;
                28)  printf '%s cho\n' "$(calc "$n1" "n * 1008 / 10000000")" ;;
                29)  printf '%s qing\n' "$(calc "$n1" "n * 15 / 1000000")" ;;
                30)  printf '%s mu\n' "$(calc "$n1" "n * 15 / 10000")" ;;
                31)  printf '%s fen\n' "$(calc "$n1" "n * 15 / 1000")" ;;
                32)  printf '%s fang zhang\n' "$(calc "$n1" "n * 9 / 100")" ;;
                33)  printf '%s li\n' "$(calc "$n1" "n * 15 / 100")" ;;
                34)  printf '%s hao\n' "$(calc "$n1" "n * 15 / 10")" ;;
                35)  printf '%s fang chi\n' "$(calc "$n1" "n * 9")" ;;
                36)  printf '%s fang cun 1915 China\n' "$(calc "$n1" "n * 900")" ;;
                37)  printf '%s qing\n' "$(calc "$n1" "n * 1628 / 100000000")" ;;
                38)  printf '%s mu\n' "$(calc "$n1" "n * 1628 / 1000000")" ;;
                39)  printf '%s fen\n' "$(calc "$n1" "n * 1628 / 100000")" ;;
                40)  printf '%s fang zhang\n' "$(calc "$n1" "n * 9766 / 100000")" ;;
                41)  printf '%s li\n' "$(calc "$n1" "n * 1628 / 10000")" ;;
                42)  printf '%s hao\n' "$(calc "$n1" "n * 1628 / 1000")" ;;
                43)  printf '%s fang chi\n' "$(calc "$n1" "n * 9766 / 1000")" ;;
                44)  printf '%s fang cun China\n' "$(calc "$n1" "n * 9766 / 10")" ;;
                45)  printf '%s rai\n' "$(calc "$n1" "n * 625 / 1000000")" ;;
                46)  printf '%s ngan\n' "$(calc "$n1" "n * 25 / 10000")" ;;
                47)  printf '%s tarang wah\n' "$(calc "$n1" "n * 25 / 100")" ;;
                48)  printf '%s plethron\n' "$(calc "$n1" "n * 1053 / 1000000")" ;;
                49)  printf '%s aroura\n' "$(calc "$n1" "n * 4211 / 1000000")" ;;
                50)  printf '%s hektos\n' "$(calc "$n1" "n * 6316 / 1000000")" ;;
                51)  printf '%s hēmiektos\n' "$(calc "$n1" "n * 1263 / 100000")" ;;
                52)  printf '%s dodecaorgion\n' "$(calc "$n1" "n * 2437 / 100000")" ;;
                53)  printf '%s decaorgion\n' "$(calc "$n1" "n * 2924 / 100000")" ;;
                54)  printf '%s akaina\n' "$(calc "$n1" "n * 1053 / 10000")" ;;
                55)  printf '%s hexapodēs o orgya\n' "$(calc "$n1" "n * 2924 / 10000")" ;;
                56)  printf '%s bema o diploum\n' "$(calc "$n1" "n * 4211 / 10000")" ;;
                57)  printf '%s pous\n' "$(calc "$n1" "n * 1053 / 100")" ;;
                58)  printf '%s saltus\n' "$(calc "$n1" "n * 4249 / 10000000000")" ;;
                59)  printf '%s centurium\n' "$(calc "$n1" "n * 17 / 10000000")" ;;
                60)  printf '%s geredium\n' "$(calc "$n1" "n * 17 / 100000")" ;;
                61)  printf '%s uger\n' "$(calc "$n1" "n * 3399 / 10000000")" ;;
                62)  printf '%s akt cuadrado\n' "$(calc "$n1" "n * 6799 / 10000000")" ;;
                63)  printf '%s klima\n' "$(calc "$n1" "n * 272 / 100000")" ;;
                64)  printf '%s akt cuadrado pequeño\n' "$(calc "$n1" "n * 2448 / 100000")" ;;
                65)  printf '%s decimpeda cuadrada\n' "$(calc "$n1" "n * 979 / 10000")" ;;
                66)  printf '%s ped cuadrado comum\n' "$(calc "$n1" "n * 979 / 100")" ;;
                67)  printf '%s ped cuadrado legal\n' "$(calc "$n1" "n * 114 / 10")" ;;
                68)  printf '%s arpent\n' "$(calc "$n1" "n * 2925 / 10000000")" ;;
                69)  printf '%s perche\n' "$(calc "$n1" "n * 2925 / 100000")" ;;
                70)  printf '%s toise quadrada\n' "$(calc "$n1" "n * 2632 / 10000")" ;;
                71)  printf '%s pied\n' "$(calc "$n1" "n * 9477 / 1000")" ;;
                72)  printf '%s pouce\n' "$(calc "$n1" "n * 1365 / 1000")" ;;
                73)  printf '%s legua\n' "$(calc "$n1" "n * 5725 / 100000000000")" ;;
                74)  printf '%s labor\n' "$(calc "$n1" "n * 1431 / 1000000000")" ;;
                75)  printf '%s caballería\n' "$(calc "$n1" "n * 2588 / 1000000000")" ;;
                76)  printf '%s yugada\n' "$(calc "$n1" "n * 3106 / 1000000000")" ;;
                77)  printf '%s fanegada\n' "$(calc "$n1" "n * 1553 / 10000000")" ;;
                78)  printf '%s aranzada\n' "$(calc "$n1" "n * 2236 / 10000000")" ;;
                79)  printf '%s cuerda de Puerto Rico\n' "$(calc "$n1" "n * 2544 / 10000000")" ;;
                80)  printf '%s celemin\n' "$(calc "$n1" "n * 1863 / 1000000")" ;;
                81)  printf '%s cuartillo\n' "$(calc "$n1" "n * 7454 / 1000000")" ;;
                82)  printf '%s estadal quadrado\n' "$(calc "$n1" "n * 8945 / 100000")" ;;
                83)  printf '%s vara quadrada\n' "$(calc "$n1" "n * 1431 / 1000")" ;;
                84)  printf '%s pie cuadrado\n' "$(calc "$n1" "n * 1288 / 100")" ;;
                85)  printf '%s braça quadrada\n' "$(calc "$n1" "n * 2066 / 10000")" ;;
                86)  printf '%s vara quadrada\n' "$(calc "$n1" "n * 8264 / 10000")" ;;
                87)  printf '%s palmo quadrado\n' "$(calc "$n1" "n * 2066 / 100")" ;;
                88)  printf '%s polegada quadrada\n' "$(calc "$n1" "n * 1322")" ;;
                89)  printf '%s desyatina país\n' "$(calc "$n1" "n * 9153 / 100000000")" ;;
                90)  printf '%s desyatina fazendeiros\n' "$(calc "$n1" "n * 6865 / 100000000")" ;;
                91)  printf '%s verst cuadrado\n' "$(calc "$n1" "n * 8787 / 10000000000")" ;;
                92)  printf '%s arshin cuadrado\n' "$(calc "$n1" "n * 1977 / 1000")" ;;
                93)  printf '%s pie cuadrado\n' "$(calc "$n1" "n * 1176 / 100")" ;;
                94)  printf '%s dulum\n' "$(calc "$n1" "n / 1000")" ;;
                95)  printf '%s dynym o dylym\n' "$(calc "$n1" "n / 1000")" ;;
                96)  printf '%s donum\n' "$(calc "$n1" "n * 2446 / 1000000")" ;;
                97)  printf '%s skales\n' "$(calc "$n1" "n / 1000")" ;;
                98)  printf '%s stremma grega\n' "$(calc "$n1" "n / 1000")" ;;
                99)  printf '%s stremma turca\n' "$(calc "$n1" "n * 7874 / 10000000")" ;;
                100) printf '%s dunam do Iraque\n' "$(calc "$n1" "n * 4 / 10000")" ;;
                101) printf '%s dönüm\n' "$(calc "$n1" "n / 1000")" ;;
                102) printf '%s dönüm antigo\n' "$(calc "$n1" "n * 1088 / 1000000")" ;;
                103) printf '%s feddan\n' "$(calc "$n1" "n * 2381 / 10000000")" ;;
                104) printf '%s kirat\n' "$(calc "$n1" "n * 5714 / 1000000")" ;;
                105) printf '%s manzana de Argentina\n' "$(calc "$n1" "n / 10000")" ;;
                106) printf '%s manzana de Belize\n' "$(calc "$n1" "n * 1197 / 10000000")" ;;
                107) printf '%s manzana de Costa Rica\n' "$(calc "$n1" "n * 1431 / 10000000")" ;;
                108) printf '%s manzana de Guatemala\n' "$(calc "$n1" "n * 1417 / 10000000")" ;;
                109) printf '%s manzana de Honduras\n' "$(calc "$n1" "n * 1434 / 10000000")" ;;
                110) printf '%s manzana de Nicaragua\n' "$(calc "$n1" "n * 1429 / 10000000")" ;;
                111) printf '%s cuadra de Argentina\n' "$(calc "$n1" "n * 5928 / 100000000")" ;;
                112) printf '%s cuadra de Chile\n' "$(calc "$n1" "n * 6359 / 100000000")" ;;
                113) printf '%s cuadra de Ecuador\n' "$(calc "$n1" "n * 1417 / 10000000")" ;;
                114) printf '%s cuadra de Paraguay\n' "$(calc "$n1" "n * 1333 / 10000000")" ;;
                115) printf '%s cuadra de Perú\n' "$(calc "$n1" "n / 10000")" ;;
                116) printf '%s cuadra de Uruguay\n' "$(calc "$n1" "n * 1355 / 10000000")" ;;
                117) printf '%s vara cuadrada de Panamá y Colombia\n' "$(calc "$n1" "n * 1563 / 1000")" ;;
                118) printf '%s vara cuadrada de Chile, Costa Rica, República Dominicana, Ecuador, El Salvador, Guatemala, Honduras, México, Nicaragua, Perú, San Tomé y Príncipe, Venezuela\n' "$(calc "$n1" "n * 1417 / 1000")" ;;
                119) printf '%s vara cuadrada de Cuba\n' "$(calc "$n1" "n * 1391 / 1000")" ;;
                120) printf '%s vara cuadrada de Argentina, Paraguay, Uruguay\n' "$(calc "$n1" "n * 1336 / 1000")" ;;
                121) printf '%s vara cuadrada de Brasil\n' "$(calc "$n1" "n * 8264 / 10000")" ;;
                122) printf '%s polegada circular\n' "$(calc "$n1" "n * 1974")" ;;
                123) printf '%s kcmil, MCM\n' "$(calc "$n1" "n * 1973525")" ;;
                124) printf '%s cmil\n' "$(calc "$n1" "n * 1973525241")" ;;
                125) printf '%s L²\n' "$(calc "$n1" "n / 1e72 * 3828")" ;;
                *)   printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n' ;;
            esac
            printf '¡CATEC le agradece tu consulta!\n'
            ;;

        2)
            read -r -p 'Ingrese un valor en l: ' n1
            printf '\nOpciones de conversión:\n'
            printf '\n 1- hl - MEDIDAS MÉTRICAS \n 2- decalitro - MEDIDAS MÉTRICAS \n 3- l - MEDIDAS MÉTRICAS \n 4- dl - MEDIDAS MÉTRICAS \n 5- cl - MEDIDAS MÉTRICAS \n 6- ml - MEDIDAS MÉTRICAS \n 7- µl - MEDIDAS MÉTRICAS \n 8- km³ - MEDIDAS MÉTRICAS \n 9- m³ - MEDIDAS MÉTRICAS \n 10- dm³ - MEDIDAS MÉTRICAS \n 11- cc - MEDIDAS MÉTRICAS \n 12- mm³ - MEDIDAS MÉTRICAS \n 13- acre-pie - EEUU LÍQUIDOS \n 14- barril (petróleo) - EEUU LÍQUIDOS \n 15- gal - EEUU LÍQUIDOS \n 16- qt - EEUU LÍQUIDOS \n 17- pt - EEUU LÍQUIDOS \n 18- gill - EEUU LÍQUIDOS \n 19- fl oz - EEUU LÍQUIDOS \n 20- fl dr - EEUU LÍQUIDOS \n 21- min - EEUU LÍQUIDOS \n 22- barril - EEUU SECOS \n 23- bu - EEUU SECOS \n 24- pk - EEUU SECOS \n 25- gal - EEUU SECOS \n 26- qt - EEUU SECOS \n 27- pt - EEUU SECOS \n 28- pt - APOTHECARIES \n 29- vaso de cristal - APOTHECARIES \n 30- taza de café del desayuno - APOTHECARIES \n 31- taza de té - APOTHECARIES \n 32- copa de vino - APOTHECARIES \n 33- ƒ℥ - APOTHECARIES \n 34- cucharada sopera - APOTHECARIES \n 35- cuchara de postre - APOTHECARIES \n 36- ƒʒ - APOTHECARIES \n 37- cucharadita - APOTHECARIES \n 38- minim - APOTHECARIES \n 39- perch - INGLATERRA \n 40- barril - INGLATERRA \n 41- bu - INGLATERRA \n 42- pk - INGLATERRA \n 43- gal - INGLATERRA \n 44- qt - INGLATERRA \n 45- pt - INGLATERRA \n 46- oz - INGLATERRA \n 47- fl dr - INGLATERRA \n 48- escrúpulo líquido - INGLATERRA \n 49- min - INGLATERRA\n'
            printf '\n 50- mi³ - EEUU/INGLATERRA \n 51- mcf - EEUU/INGLATERRA \n 52- yd³ - EEUU/INGLATERRA \n 53- ccf - EEUU/INGLATERRA \n 54- ft³ - EEUU/INGLATERRA \n 55- in³ - EEUU/INGLATERRA\n'
            printf '\n 56- tun - INGLATERRA|VINO \n 57- butt - INGLATERRA|VINO \n 58- puncheon - INGLATERRA|VINO \n 59- hogsheads - INGLATERRA|VINO \n 60- tierce - INGLATERRA|VINO \n 61- barril - INGLATERRA|VINO \n 62- rundlet - INGLATERRA|VINO\n'
            printf '\n 63- hogsheads - INGLATERRA|CERVEZA \n 64- barril - INGLATERRA|CERVEZA \n 65- kilderkin - INGLATERRA|CERVEZA \n 66- firkin - INGLATERRA|CERVEZA \n 67- pin - INGLATERRA|CERVEZA\n'
            printf '\n 68- Barril de cerveza estadounidense - EEUU|CERVEZA \n 69- Medio barril de cerveza estadounidense - EEUU|CERVEZA \n 70- Barril de cerveza estadounidense (típico) - EEUU|CERVEZA \n 71- Cuarto de barril de cerveza estadounidense - EEUU|CERVEZA\n'
            printf '\n 72- taza - EEUU~GASTRONOMÍA \n 73- cucharada sopera - EEUU~GASTRONOMÍA \n 74- cucharadita - EEUU~GASTRONOMÍA\n'
            printf '\n 75- cucharada sopera - AUSTRALIA~GASTRONOMÍA \n 76- cuchara de postre - AUSTRALIA~GASTRONOMÍA \n 77- cucharadita - AUSTRALIA~GASTRONOMÍA\n'
            printf '\n 78- taza - GASTRONOMÍA \n 79- cucharada sopera - GASTRONOMÍA \n 80- cucharadita - GASTRONOMÍA\n'
            printf '\n 81- L³ - UNIDADES NATURALES\n'
            printf '\n 82- pc³ - ASTRONOMÍA \n 83- año-luz cúbico - ASTRONOMÍA \n 84- minuto-luz cúbico - ASTRONOMÍA \n 85- segundo-luz cúbico - ASTRONOMÍA\n'
            printf '\n 86- tonelaje - NAVAL \n 87- tonelada de registro - NAVAL \n 88- Sistema universal de medición del Canal de Panamá - NAVAL\n'
            printf '\n 89- millón de pies-tabla (mmfbm, mmbdft, mmbf) - MADERA \n 90- cuerda - MADERA \n 91- mil pies tablares (mfbm, mbdft, mbf) - MADERA \n 92- HT - MADERA \n 93- tonelada cúbica de madera - MADERA \n 94- estere - MADERA \n 95- pie hoppus, ft³ hoppus (h ft) - MADERA \n 96- pie tablar (fbmm, bdft, bf) - MADERA\n'
            printf '\n 97- sai - JAPÓN \n 98- shaku - JAPÓN \n 99- go - JAPÓN \n 100- sho - JAPÓN \n 101- to - JAPÓN \n 102- koku - JAPÓN\n'
            printf '\n 103- dan - CHINA 1915#1930 \n 104- hu - CHINA 1915#1930 \n 105- dou - CHINA 1915#1930 \n 106- sheng - CHINA 1915#1930 \n 107- ge - CHINA 1915#1930 \n 108- shao - CHINA 1915#1930\n'
            printf '\n 109- dan - CHINA 1930#HOY \n 110- dou - CHINA 1930#HOY \n 111- sheng - CHINA 1930#HOY \n 112- ge - CHINA 1930#HOY \n 113- shao - CHINA 1930#HOY \n 114- cuo - CHINA 1930#HOY\n'
            printf '\n 115- kwian - TAILÂNDIA \n 116- sat - TAILÂNDIA \n 117- thang - TAILÂNDIA \n 118- thanan - TAILÂNDIA \n 119- fai mue - TAILÂNDIA \n 120- kam mue - TAILÂNDIA \n 121- yip mue - TAILÂNDIA\n'
            printf '\n 122- medimnos - GRECIA ÁTICO SECO \n 123- hekteus - GRECIA ÁTICO SECO \n 124- hēmiekton - GRECIA ÁTICO SECO \n 125- choinix - GRECIA ÁTICO SECO \n 126- xestēs - GRECIA ÁTICO SECO \n 127- kotylē o hēmina - GRECIA ÁTICO SECO \n 128- oxybathon - GRECIA ÁTICO SECO \n 129- kyathos - GRECIA ÁTICO SECO \n 130- kochliarion - GRECIA ÁTICO SECO\n'
            printf '\n 131- metrētēs - GRECIA ÁTICO LÍQUIDO \n 132- keramion - GRECIA ÁTICO LÍQUIDO \n 133- chous - GRECIA ÁTICO LÍQUIDO \n 134- xestēs - GRECIA ÁTICO LÍQUIDO \n 135- kotylē, tryblion o hēmina - GRECIA ÁTICO LÍQUIDO \n 136- tetarton, hēmikotylē - GRECIA ÁTICO LÍQUIDO \n 137- oxybathon - GRECIA ÁTICO LÍQUIDO \n 138- kyathos - GRECIA ÁTICO LÍQUIDO \n 139- konchē - GRECIA ÁTICO LÍQUIDO \n 140- mystron - GRECIA ÁTICO LÍQUIDO \n 141- chēmē - GRECIA ÁTICO LÍQUIDO \n 142- kochliarion - GRECIA ÁTICO LÍQUIDO\n'
            printf '\n 143- culeus - ROMA \n 144- amphora quadrantal - ROMA \n 145- urna - ROMA \n 146- modius castrensis - ROMA \n 147- modius - ROMA \n 148- semimodius - ROMA \n 149- congius - ROMA \n 150- sextarius - ROMA \n 151- hemina - ROMA \n 152- cotyla - ROMA \n 153- triens - ROMA \n 154- quartarius - ROMA \n 155- sextans - ROMA \n 156- acetabulum - ROMA \n 157- cyathus - ROMA \n 158- ligula - ROMA\n'
            printf '\n 159- cahíz - ESPAÑA ANTIGUA SECO \n 160- fanega - ESPAÑA ANTIGUA SECO \n 161- cuartilla - ESPAÑA ANTIGUA SECO \n 162- celemín - ESPAÑA ANTIGUA SECO \n 163- medio - ESPAÑA ANTIGUA SECO \n 164- cuartillo - ESPAÑA ANTIGUA SECO \n 165- ochavo - ESPAÑA ANTIGUA SECO\n'
            printf '\n 166- moyo - ESPAÑA ANTIGUA LÍQUIDO \n 167- cántara - ESPAÑA ANTIGUA LÍQUIDO \n 168- arroba - ESPAÑA ANTIGUA LÍQUIDO \n 169- azumbre - ESPAÑA ANTIGUA LÍQUIDO \n 170- botella - ESPAÑA ANTIGUA LÍQUIDO \n 171- cuartillo - ESPAÑA ANTIGUA LÍQUIDO \n 172- copa - ESPAÑA ANTIGUA LÍQUIDO \n 173- panilla - ESPAÑA ANTIGUA LÍQUIDO \n 174- cortadillo - ESPAÑA ANTIGUA LÍQUIDO\n'
            printf '\n 175- moio - PORTUGAL ANTIGUO SECO \n 176- fanga - PORTUGAL ANTIGUO SECO \n 177- alqueire - PORTUGAL ANTIGUO SECO \n 178- quarta - PORTUGAL ANTIGUO SECO \n 179- oitava - PORTUGAL ANTIGUO SECO \n 180- maquia - PORTUGAL ANTIGUO SECO \n 181- selamim - PORTUGAL ANTIGUO SECO \n 182- meio-selamim - PORTUGAL ANTIGUO SECO \n 183- quarto de selamim - PORTUGAL ANTIGUO SECO\n'
            printf '\n 184- tonel - PORTUGAL ANTIGUO LÍQUIDO \n 185- pipa - PORTUGAL ANTIGUO LÍQUIDO \n 186- almude - PORTUGAL ANTIGUO LÍQUIDO \n 187- cântaro - PORTUGAL ANTIGUO LÍQUIDO \n 188- pote - PORTUGAL ANTIGUO LÍQUIDO \n 189- canada - PORTUGAL ANTIGUO LÍQUIDO \n 190- quartilho - PORTUGAL ANTIGUO LÍQUIDO \n 191- meio-quartilho - PORTUGAL ANTIGUO LÍQUIDO \n 192- quarto de quartilho - PORTUGAL ANTIGUO LÍQUIDO\n'
            printf '\n 193- minot - FRANCÉS ANTIGUO \n 194- litron - FRANCÉS ANTIGUO\n'
            printf '\n 195- cetverik - RUSIA ANTIGUA SECA \n 196- vedro - RUSIA ANTIGUA SECA \n 197- garnetz - RUSIA ANTIGUA SECA\n'
            printf '\n 198- vedro - RUSIA ANTIGUA LÍQUIDA \n 199- shtoff - RUSIA ANTIGUA LÍQUIDA \n 200- chetvert - RUSIA ANTIGUA LÍQUIDA \n 201- botella de vino - RUSIA ANTIGUA LÍQUIDA \n 202- botella de vodka - RUSIA ANTIGUA LÍQUIDA \n 203- charka - RUSIA ANTIGUA LÍQUIDA \n 204- shkalik - RUSIA ANTIGUA LÍQUIDA\n'
            printf '\n 205- coro - BIBLIA SECO \n 206- letec - BIBLIA SECO \n 207- efa - BIBLIA SECO \n 208- seá - BIBLIA SECO \n 209- cabe - BIBLIA SECO \n 210- log - BIBLIA SECO \n 211- bezah - BIBLIA SECO \n 212- kezayit - BIBLIA SECO\n'
            printf '\n 213- bato - BIBLIA LÍQUIDO \n 214- hin - BIBLIA LÍQUIDO \n 215- log - BIBLIA LÍQUIDO\n'

            read -r -p $'\n¿A qué unidad quieres convertir los l? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                1)   printf '%s hl\n' "$(calc "$n1" "n / 100")" ;;
                2)   printf '%s decalitro\n' "$(calc "$n1" "n / 10")" ;;
                3)   printf '%s l\n' "$(calc "$n1" "n")" ;;
                4)   printf '%s dl\n' "$(calc "$n1" "n * 10")" ;;
                5)   printf '%s cl\n' "$(calc "$n1" "n * 100")" ;;
                6)   printf '%s ml\n' "$(calc "$n1" "n * 1000")" ;;
                7)   printf '%s µl\n' "$(calc "$n1" "n * 1000000")" ;;
                8)   printf '%s km³\n' "$(calc "$n1" "n / 1000000000000")" ;;
                9)   printf '%s m³\n' "$(calc "$n1" "n / 1000")" ;;
                10)  printf '%s dm³\n' "$(calc "$n1" "n")" ;;
                11)  printf '%s cc\n' "$(calc "$n1" "n * 1000")" ;;
                12)  printf '%s mm³\n' "$(calc "$n1" "n * 1000000")" ;;
                13)  printf '%s acre-pie\n' "$(calc "$n1" "n / 10000000000 * 8107")" ;;
                14)  printf '%s barril (petróleo)\n' "$(calc "$n1" "n / 100000 * 629")" ;;
                15)  printf '%s gal\n' "$(calc "$n1" "n / 10000 * 2642")" ;;
                16)  printf '%s qt\n' "$(calc "$n1" "n / 1000 * 1057")" ;;
                17)  printf '%s pt\n' "$(calc "$n1" "n / 1000 * 2113")" ;;
                18)  printf '%s gill\n' "$(calc "$n1" "n / 1000 * 8454")" ;;
                19)  printf '%s fl oz\n' "$(calc "$n1" "n / 100 * 3381")" ;;
                20)  printf '%s fl dr\n' "$(calc "$n1" "n / 10 * 2705")" ;;
                21)  printf '%s min\n' "$(calc "$n1" "n * 16231")" ;;
                22)  printf '%s barril\n' "$(calc "$n1" "n / 1000000 * 8648")" ;;
                23)  printf '%s bu\n' "$(calc "$n1" "n / 100000 * 2838")" ;;
                24)  printf '%s pk\n' "$(calc "$n1" "n / 10000 * 1135")" ;;
                25)  printf '%s gal\n' "$(calc "$n1" "n / 1000 * 227")" ;;
                26)  printf '%s qt\n' "$(calc "$n1" "n / 10000 * 9081")" ;;
                27)  printf '%s pt\n' "$(calc "$n1" "n / 1000 * 1816")" ;;
                28)  printf '%s pt\n' "$(calc "$n1" "n / 1000 * 2113")" ;;
                29)  printf '%s vaso de cristal\n' "$(calc "$n1" "n / 1000 * 4227")" ;;
                30)  printf '%s taza de café del desayuno\n' "$(calc "$n1" "n / 1000 * 4227")" ;;
                31)  printf '%s taza de té\n' "$(calc "$n1" "n / 1000 * 6763")" ;;
                32)  printf '%s copa de vino\n' "$(calc "$n1" "n / 100 * 1691")" ;;
                33)  printf '%s ƒ℥\n' "$(calc "$n1" "n / 100 * 3381")" ;;
                34)  printf '%s cucharada sopera\n' "$(calc "$n1" "n / 100 * 6763")" ;;
                35)  printf '%s cuchara de postre\n' "$(calc "$n1" "n / 10 * 1353")" ;;
                36)  printf '%s ƒʒ\n' "$(calc "$n1" "n / 10 * 2705")" ;;
                37)  printf '%s cucharadita\n' "$(calc "$n1" "n / 10 * 2705")" ;;
                38)  printf '%s minim\n' "$(calc "$n1" "n * 16231")" ;;
                39)  printf '%s perch\n' "$(calc "$n1" "n / 1000000 * 1427")" ;;
                40)  printf '%s barril\n' "$(calc "$n1" "n / 100000 * 611")" ;;
                41)  printf '%s bu\n' "$(calc "$n1" "n / 10000 * 275")" ;;
                42)  printf '%s pk\n' "$(calc "$n1" "n / 100 * 11")" ;;
                43)  printf '%s gal\n' "$(calc "$n1" "n / 100 * 22")" ;;
                44)  printf '%s qt\n' "$(calc "$n1" "n / 10000 * 8799")" ;;
                45)  printf '%s pt\n' "$(calc "$n1" "n / 100 * 176")" ;;
                46)  printf '%s oz\n' "$(calc "$n1" "n / 10 * 352")" ;;
                47)  printf '%s fl dr\n' "$(calc "$n1" "n / 10 * 2816")" ;;
                48)  printf '%s escrúpulo líquido\n' "$(calc "$n1" "n / 10 * 8447")" ;;
                49)  printf '%s min\n' "$(calc "$n1" "n * 16894")" ;;
                50)  printf '%s mi³\n' "$(calc "$n1" "n / 1e16 * 2399")" ;;
                51)  printf '%s mcf\n' "$(calc "$n1" "n / 100000000 * 3531")" ;;
                52)  printf '%s yd³\n' "$(calc "$n1" "n / 1000000 * 1308")" ;;
                53)  printf '%s ccf\n' "$(calc "$n1" "n / 10000000 * 3531")" ;;
                54)  printf '%s ft³\n' "$(calc "$n1" "n / 100000 * 3531")" ;;
                55)  printf '%s in³\n' "$(calc "$n1" "n / 100 * 6102")" ;;
                56)  printf '%s tun\n' "$(calc "$n1" "n / 1000000 * 1047")" ;;
                57)  printf '%s butt\n' "$(calc "$n1" "n / 1000000 * 2095")" ;;
                58)  printf '%s puncheon\n' "$(calc "$n1" "n / 1000000 * 3142")" ;;
                59)  printf '%s hogsheads\n' "$(calc "$n1" "n / 100000 * 419")" ;;
                60)  printf '%s tierce\n' "$(calc "$n1" "n / 1000000 * 6285")" ;;
                61)  printf '%s barril\n' "$(calc "$n1" "n / 100000 * 838")" ;;
                62)  printf '%s rundlet\n' "$(calc "$n1" "n / 100000 * 1466")" ;;
                63)  printf '%s hogsheads\n' "$(calc "$n1" "n / 1000000 * 1018")" ;;
                64)  printf '%s barril\n' "$(calc "$n1" "n / 100000 * 611")" ;;
                65)  printf '%s kilderkin\n' "$(calc "$n1" "n / 100000 * 1222")" ;;
                66)  printf '%s firkin\n' "$(calc "$n1" "n / 100000 * 1222 * 2")" ;;
                67)  printf '%s pin\n' "$(calc "$n1" "n / 100000 * 1222 * 4")" ;;
                68)  printf '%s Barril de cerveza estadounidense\n' "$(calc "$n1" "n / 1000000 * 8522")" ;;
                69)  printf '%s Medio barril de cerveza estadounidense\n' "$(calc "$n1" "n / 100000 * 1704")" ;;
                70)  printf '%s Barril de cerveza estadounidense (típico)\n' "$(calc "$n1" "n / 100000 * 1704")" ;;
                71)  printf '%s Cuarto de barril de cerveza estadounidense\n' "$(calc "$n1" "n / 100000 * 3409")" ;;
                72)  printf '%s taza\n' "$(calc "$n1" "n / 1000 * 4227")" ;;
                73)  printf '%s cucharada sopera\n' "$(calc "$n1" "n / 100 * 6763")" ;;
                74)  printf '%s cucharadita\n' "$(calc "$n1" "n / 10 * 2029")" ;;
                75)  printf '%s cucharada sopera\n' "$(calc "$n1" "n * 50")" ;;
                76)  printf '%s cuchara de postre\n' "$(calc "$n1" "n * 100")" ;;
                77)  printf '%s cucharadita\n' "$(calc "$n1" "n * 200")" ;;
                78)  printf '%s taza\n' "$(calc "$n1" "n / 1000 * 4167")" ;;
                79)  printf '%s cucharada sopera\n' "$(calc "$n1" "n / 100 * 6667")" ;;
                80)  printf '%s cucharadita\n' "$(calc "$n1" "n * 200")" ;;
                81)  printf '%s L³\n' "$(calc "$n1" "n * 2.3673177579607e101")" ;;
                82)  printf '%s pc³\n' "$(calc "$n1" "n / 1e56 * 3404")" ;;
                83)  printf '%s año-luz cúbico\n' "$(calc "$n1" "n / 1e54 * 1181")" ;;
                84)  printf '%s minuto-luz cúbico\n' "$(calc "$n1" "n / 1e37 * 1718")" ;;
                85)  printf '%s segundo-luz cúbico\n' "$(calc "$n1" "n / 1e32 * 3711")" ;;
                86)  printf '%s tonelaje\n' "$(calc "$n1" "n / 100000 * 14")" ;;
                87)  printf '%s tonelada de registro\n' "$(calc "$n1" "n / 10000000 * 3531")" ;;
                88)  printf '%s Sistema universal de medición del Canal de Panamá\n' "$(calc "$n1" "n / 10000000 * 3531")" ;;
                89)  printf '%s millón de pies-tabla (mmfbm, mmbdft, mmbf)\n' "$(calc "$n1" "n / 10000000000 * 4238")" ;;
                90)  printf '%s cuerda\n' "$(calc "$n1" "n / 10000000 * 2759")" ;;
                91)  printf '%s mil pies tablares (mfbm, mbdft, mbf)\n' "$(calc "$n1" "n / 10000000 * 4238")" ;;
                92)  printf '%s HT\n' "$(calc "$n1" "n / 10000000 * 5547")" ;;
                93)  printf '%s tonelada cúbica de madera\n' "$(calc "$n1" "n / 10000000 * 8829")" ;;
                94)  printf '%s estere\n' "$(calc "$n1" "n / 1000 * 1")" ;;
                95)  printf '%s pie hoppus, ft³ hoppus (h ft)\n' "$(calc "$n1" "n / 100000 * 2774")" ;;
                96)  printf '%s pie tablar (fbmm, bdft, bf)\n' "$(calc "$n1" "n / 10000 * 4238")" ;;
                97)  printf '%s sai\n' "$(calc "$n1" "n / 10 * 5544")" ;;
                98)  printf '%s shaku\n' "$(calc "$n1" "n / 100 * 5544")" ;;
                99)  printf '%s go\n' "$(calc "$n1" "n / 1000 * 5544")" ;;
                100) printf '%s sho\n' "$(calc "$n1" "n / 10000 * 5544")" ;;
                101) printf '%s to\n' "$(calc "$n1" "n / 100000 * 5544")" ;;
                102) printf '%s koku\n' "$(calc "$n1" "n / 1000000 * 5544")" ;;
                103) printf '%s dan\n' "$(calc "$n1" "n / 1000000 * 9657")" ;;
                104) printf '%s hu\n' "$(calc "$n1" "n / 100000 * 1931")" ;;
                105) printf '%s dou\n' "$(calc "$n1" "n / 100000 * 9657")" ;;
                106) printf '%s sheng\n' "$(calc "$n1" "n / 10000 * 9657")" ;;
                107) printf '%s ge\n' "$(calc "$n1" "n / 1000 * 9657")" ;;
                108) printf '%s shao\n' "$(calc "$n1" "n / 100 * 9657")" ;;
                109) printf '%s dan\n' "$(calc "$n1" "n / 100")" ;;
                110) printf '%s dou\n' "$(calc "$n1" "n / 10")" ;;
                111) printf '%s sheng\n' "$(calc "$n1" "n")" ;;
                112) printf '%s ge\n' "$(calc "$n1" "n * 10")" ;;
                113) printf '%s shao\n' "$(calc "$n1" "n * 100")" ;;
                114) printf '%s cuo\n' "$(calc "$n1" "n * 1000")" ;;
                115) printf '%s kwian\n' "$(calc "$n1" "n * 5 / 10000")" ;;
                116) printf '%s sat\n' "$(calc "$n1" "n * 4 / 100")" ;;
                117) printf '%s thang\n' "$(calc "$n1" "n * 5 / 100")" ;;
                118) printf '%s thanan\n' "$(calc "$n1" "n * 1")" ;;
                119) printf '%s fai mue\n' "$(calc "$n1" "n * 8")" ;;
                120) printf '%s kam mue\n' "$(calc "$n1" "n * 32")" ;;
                121) printf '%s yip mue\n' "$(calc "$n1" "n * 128")" ;;
                122) printf '%s medimnos\n' "$(calc "$n1" "n / 100000 * 1957")" ;;
                123) printf '%s hekteus\n' "$(calc "$n1" "n / 10000 * 1174")" ;;
                124) printf '%s hēmiekton\n' "$(calc "$n1" "n / 10000 * 2348")" ;;
                125) printf '%s choinix\n' "$(calc "$n1" "n / 10000 * 9393")" ;;
                126) printf '%s xestēs\n' "$(calc "$n1" "n / 1000 * 1879")" ;;
                127) printf '%s kotylē o hēmina\n' "$(calc "$n1" "n / 1000 * 3757")" ;;
                128) printf '%s oxybathon\n' "$(calc "$n1" "n / 100 * 1503")" ;;
                129) printf '%s kyathos\n' "$(calc "$n1" "n / 100 * 2254")" ;;
                130) printf '%s kochliarion\n' "$(calc "$n1" "n / 10 * 2254")" ;;
                131) printf '%s metrētēs\n' "$(calc "$n1" "n / 100000 * 2609")" ;;
                132) printf '%s keramion\n' "$(calc "$n1" "n / 100000 * 3914")" ;;
                133) printf '%s chous\n' "$(calc "$n1" "n / 10000 * 3131")" ;;
                134) printf '%s xestēs\n' "$(calc "$n1" "n / 1000 * 1879")" ;;
                135) printf '%s kotylē, tryblion o hēmina\n' "$(calc "$n1" "n / 1000 * 3757")" ;;
                136) printf '%s tetarton, hēmikotylē\n' "$(calc "$n1" "n / 1000 * 7514")" ;;
                137) printf '%s oxybathon\n' "$(calc "$n1" "n / 100 * 1503")" ;;
                138) printf '%s kyathos\n' "$(calc "$n1" "n / 100 * 2254")" ;;
                139) printf '%s konchē\n' "$(calc "$n1" "n / 100 * 4509")" ;;
                140) printf '%s mystron\n' "$(calc "$n1" "n / 100 * 9017")" ;;
                141) printf '%s chēmē\n' "$(calc "$n1" "n / 10 * 1127")" ;;
                142) printf '%s kochliarion\n' "$(calc "$n1" "n / 10 * 2254")" ;;
                143) printf '%s culeus\n' "$(calc "$n1" "n / 1000000 * 1928")" ;;
                144) printf '%s amphora quadrantal\n' "$(calc "$n1" "n / 100000 * 3856")" ;;
                145) printf '%s urna\n' "$(calc "$n1" "n / 100000 * 7712")" ;;
                146) printf '%s modius castrensis\n' "$(calc "$n1" "n / 100000 * 7712")" ;;
                147) printf '%s modius\n' "$(calc "$n1" "n / 10000 * 1157")" ;;
                148) printf '%s semimodius\n' "$(calc "$n1" "n / 10000 * 2314")" ;;
                149) printf '%s congius\n' "$(calc "$n1" "n / 10000 * 3085")" ;;
                150) printf '%s sextarius\n' "$(calc "$n1" "n / 1000 * 1851")" ;;
                151) printf '%s hemina\n' "$(calc "$n1" "n / 1000 * 3702")" ;;
                152) printf '%s cotyla\n' "$(calc "$n1" "n / 1000 * 3702")" ;;
                153) printf '%s triens\n' "$(calc "$n1" "n / 1000 * 5552")" ;;
                154) printf '%s quartarius\n' "$(calc "$n1" "n / 1000 * 7403")" ;;
                155) printf '%s sextans\n' "$(calc "$n1" "n / 10 * 111")" ;;
                156) printf '%s acetabulum\n' "$(calc "$n1" "n / 100 * 1481")" ;;
                157) printf '%s cyathus\n' "$(calc "$n1" "n / 100 * 2221")" ;;
                158) printf '%s ligula\n' "$(calc "$n1" "n / 100 * 8884")" ;;
                159) printf '%s cahíz\n' "$(calc "$n1" "n / 1000000 * 1502")" ;;
                160) printf '%s fanega\n' "$(calc "$n1" "n / 100000 * 1802")" ;;
                161) printf '%s cuartilla\n' "$(calc "$n1" "n / 100000 * 7209")" ;;
                162) printf '%s celemín\n' "$(calc "$n1" "n / 10000 * 2163")" ;;
                163) printf '%s medio\n' "$(calc "$n1" "n / 10000 * 4325")" ;;
                164) printf '%s cuartillo\n' "$(calc "$n1" "n / 10000 * 8651")" ;;
                165) printf '%s ochavo\n' "$(calc "$n1" "n / 10000 * 2163")" ;;
                166) printf '%s moyo\n' "$(calc "$n1" "n / 1000000 * 3875")" ;;
                167) printf '%s cántara\n' "$(calc "$n1" "n / 1000 * 62")" ;;
                168) printf '%s arroba\n' "$(calc "$n1" "n / 1000 * 62")" ;;
                169) printf '%s azumbre\n' "$(calc "$n1" "n / 1000 * 496")" ;;
                170) printf '%s botella\n' "$(calc "$n1" "n / 1000 * 1323")" ;;
                171) printf '%s cuartillo\n' "$(calc "$n1" "n / 1000 * 1984")" ;;
                172) printf '%s copa\n' "$(calc "$n1" "n / 1000 * 7937")" ;;
                173) printf '%s panilla\n' "$(calc "$n1" "n / 1000 * 7943")" ;;
                174) printf '%s cortadillo\n' "$(calc "$n1" "n / 1000 * 7937")" ;;
                175) printf '%s moio\n' "$(calc "$n1" "n / 1000000 * 1208")" ;;
                176) printf '%s fanga\n' "$(calc "$n1" "n / 100000 * 1812")" ;;
                177) printf '%s alqueire\n' "$(calc "$n1" "n / 100000 * 7246")" ;;
                178) printf '%s quarta\n' "$(calc "$n1" "n / 10000 * 2899")" ;;
                179) printf '%s oitava\n' "$(calc "$n1" "n / 10000 * 5797")" ;;
                180) printf '%s maquia\n' "$(calc "$n1" "n / 1000 * 1159")" ;;
                181) printf '%s selamim\n' "$(calc "$n1" "n / 1000 * 2319")" ;;
                182) printf '%s meio-selamim\n' "$(calc "$n1" "n / 1000 * 4638")" ;;
                183) printf '%s quarto de selamim\n' "$(calc "$n1" "n / 1000 * 9275")" ;;
                184) printf '%s tonel\n' "$(calc "$n1" "n / 100000 * 119")" ;;
                185) printf '%s pipa\n' "$(calc "$n1" "n / 1000000 * 2381")" ;;
                186) printf '%s almude\n' "$(calc "$n1" "n / 100000 * 5952")" ;;
                187) printf '%s cântaro\n' "$(calc "$n1" "n / 100000 * 5952")" ;;
                188) printf '%s pote\n' "$(calc "$n1" "n / 1000 * 119")" ;;
                189) printf '%s canada\n' "$(calc "$n1" "n / 10000 * 7143")" ;;
                190) printf '%s quartilho\n' "$(calc "$n1" "n / 1000 * 2857")" ;;
                191) printf '%s meio-quartilho\n' "$(calc "$n1" "n / 1000 * 5714")" ;;
                192) printf '%s quarto de quartilho\n' "$(calc "$n1" "n / 100 * 1143")" ;;
                193) printf '%s minot\n' "$(calc "$n1" "n / 100000 * 2941")" ;;
                194) printf '%s litron\n' "$(calc "$n1" "n / 1000 * 1203")" ;;
                195) printf '%s cetverik\n' "$(calc "$n1" "n / 100000 * 3811")" ;;
                196) printf '%s vedro\n' "$(calc "$n1" "n / 10000 * 813")" ;;
                197) printf '%s garnetz\n' "$(calc "$n1" "n / 10000 * 3049")" ;;
                198) printf '%s vedro\n' "$(calc "$n1" "n / 10000 * 813")" ;;
                199) printf '%s shtoff\n' "$(calc "$n1" "n / 1000 * 813")" ;;
                200) printf '%s chetvert\n' "$(calc "$n1" "n / 10000 * 3252")" ;;
                201) printf '%s botella de vino\n' "$(calc "$n1" "n / 1000 * 1301")" ;;
                202) printf '%s botella de vodka\n' "$(calc "$n1" "n / 1000 * 1626")" ;;
                203) printf '%s charka\n' "$(calc "$n1" "n / 100 * 813")" ;;
                204) printf '%s shkalik\n' "$(calc "$n1" "n / 100 * 1626")" ;;
                205) printf '%s coro\n' "$(calc "$n1" "n / 1000000 * 4545")" ;;
                206) printf '%s letec\n' "$(calc "$n1" "n / 1000000 * 9091")" ;;
                207) printf '%s efa\n' "$(calc "$n1" "n / 100000 * 4545")" ;;
                208) printf '%s seá\n' "$(calc "$n1" "n / 10000 * 1364")" ;;
                209) printf '%s cabe\n' "$(calc "$n1" "n / 10000 * 8182")" ;;
                210) printf '%s log\n' "$(calc "$n1" "n / 1000 * 3273")" ;;
                211) printf '%s bezah\n' "$(calc "$n1" "n / 100 * 1964")" ;;
                212) printf '%s kezayit\n' "$(calc "$n1" "n / 100 * 3927")" ;;
                213) printf '%s bato\n' "$(calc "$n1" "n / 100000 * 4545")" ;;
                214) printf '%s him\n' "$(calc "$n1" "n / 10000 * 2727")" ;;
                215) printf '%s log\n' "$(calc "$n1" "n / 1000 * 3273")" ;;
                *)   printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n' ;;
            esac
            printf '¡CATEC le agradece tu consulta!\n'
            ;;

        3)
            read -r -p 'Ingrese un valor en km: ' n1
            printf '\nOpciones de conversión:\n'
            printf '\n 1- km - MEDIDAS MÉTRICAS \n 2- hm - MEDIDAS MÉTRICAS \n 3- dam - MEDIDAS MÉTRICAS \n 4- m - MEDIDAS MÉTRICAS \n 5- dm - MEDIDAS MÉTRICAS \n 6- cm - MEDIDAS MÉTRICAS \n 7- mm - MEDIDAS MÉTRICAS \n 8- mícron - MEDIDAS MÉTRICAS \n 9- nm - MEDIDAS MÉTRICAS \n 10- Å - MEDIDAS MÉTRICAS \n 11- legua - EUA E INGLATERRA \n 12- mi - EUA E INGLATERRA \n 13- land - EEUU Y INGLATERRA \n 14- furlong - EEUU Y INGLATERRA \n 15- bolt - EEUU Y INGLATERRA \n 16- chain - EEUU Y INGLATERRA \n 17- pole - EEUU Y INGLATERRA \n 18- rd - EEUU Y INGLATERRA \n 19- perch - EEUU Y INGLATERRA \n 20- yd - EEUU Y INGLATERRA \n 21- ft - EEUU Y INGLATERRA \n 22- palmo - EEUU Y INGLATERRA \n 23- hand - EEUU Y INGLATERRA \n 24- in - EEUU Y INGLATERRA \n 25- línea - EEUU Y INGLATERRA \n 26- mil - EEUU Y INGLATERRA \n 27- micropulgada - EEUU Y INGLATERRA\n'
            printf '\n 28- legua - INGLATERRA \n 29- mi - INGLATERRA \n 30- land - INGLATERRA \n 31- skein - INGLATERRA \n 32- bolt - INGLATERRA \n 33- shackle - INGLATERRA \n 34- furlong - INGLATERRA \n 35- corriente - INGLATERRA \n 36- rope - INGLATERRA \n 37- pole - INGLATERRA \n 38- goad - INGLATERRA \n 39- ell - INGLATERRA \n 40- yd - INGLATERRA \n 41- ritmo - INGLATERRA \n 42- codo - INGLATERRA \n 43- ft - INGLATERRA \n 44- palmo - INGLATERRA \n 45- nail - INGLATERRA \n 46- shaftment - INGLATERRA \n 47- hd - INGLATERRA \n 48- plm - INGLATERRA \n 49- in - INGLATERRA \n 50- finger - INGLATERRA \n 51- digitus - INGLATERRA \n 52- granos de cebada - INGLATERRA \n 53- semillas de amapola - INGLATERRA \n 54- línea - INGLATERRA \n 55- botón - INGLATERRA \n 56- calibre - INGLATERRA \n 57- thou - INGLATERRA \n 58- mil - INGLATERRA\n'
            printf '\n 59- furlong - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 60- corriente de ramsden - ingeniería - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 61- corriente de gunter - agrimensor - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 62- corriente de gurley - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 63- polo de gunter - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 64- yard de gunter - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 65- link de ramsden - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 66- link de gunter - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 67- link de gurley - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU \n 68- pie de gunter - SERVICIO DE AGRICULTURA Y TOPOGRAFÍA DE EEUU\n'
            printf '\n 69- naut.leg - NÁUTICA \n 70- naut.mi - NÁUTICA \n 71- cbl - NÁUTICA \n 72- fath - NÁUTICA\n'
            printf '\n 73- milla marítima estadounidense - NÁUTICA EEUU \n 74- cable estadounidense - NÁUTICA EEUU \n 75- fath - NÁUTICA EEUU\n'
            printf '\n 76- puntera del almirantazgo - NÁUTICA INGLATERRA \n 77- suboficial del almirantazgo - NÁUTICA INGLATERRA\n'
            printf '\n 78- cuadra de la Argentina - ESPAÑA \n 79- cuadra de la Bolivia - ESPAÑA \n 80- cuadra del Chile - ESPAÑA \n 81- cuadra de la Colombia - ESPAÑA \n 82- cuadra del Ecuador - ESPAÑA \n 83- cuadra de la Nicaragua - ESPAÑA \n 84- cuadra del Paraguay - ESPAÑA \n 85- cuadra del Uruguay - ESPAÑA \n 86- vara de la Argentina - ESPAÑA \n 87- vara del Brasil - ESPAÑA \n 88- vara del Chile - ESPAÑA \n 89- vara de la Colombia - ESPAÑA \n 90- vara de la Costa Rica - ESPAÑA \n 91- vara del Cuba - ESPAÑA \n 92- vara de la República Dominicana - ESPAÑA \n 93- vara del Ecuador - ESPAÑA \n 94- vara del El Salvador - ESPAÑA \n 95- vara de la Guatemala - ESPAÑA \n 96- vara del Honduras - ESPAÑA \n 97- vara del México - ESPAÑA \n 98- vara de la Nicaragua - ESPAÑA \n 99- vara del Panamá - ESPAÑA \n 100- vara del Paraguay - ESPAÑA \n 101- vara del Peru - peruano - ESPAÑA \n 102- vara del Peru - español - ESPAÑA \n 103- vara del Uruguay - ESPAÑA \n 104- vara del San Tomé e Príncipe - ESPAÑA \n 105- vara de la Venezuela - ESPAÑA\n'
            printf '\n 106- ri - JAPÓN \n 107- cho - JAPÓN \n 108- jo - JAPÓN \n 109- hiro - JAPÓN \n 110- ken - JAPÓN \n 111- shaku - JAPÓN \n 112- sun - JAPÓN \n 113- bu - JAPÓN \n 114- rin - JAPÓN \n 115- mo - JAPÓN\n'
            printf '\n 116- li - CHINA 1915#1930 \n 117- yin - CHINA 1915#1930 \n 118- zhang - CHINA 1915#1930 \n 119- bu - CHINA 1915#1930 \n 120- chi - CHINA 1915#1930 \n 121- cun - CHINA 1915#1930 \n 122- fen - CHINA 1915#1930 \n 123- li - CHINA 1915#1930 \n 124- hao - CHINA 1915#1930 \n 125- si - CHINA 1915#1930 \n 126- hu - CHINA 1915#1930\n'
            printf '\n 127- li - CHINA 1930#HOY \n 128- dou - CHINA 1930#HOY \n 129- sheng - CHINA 1930#HOY \n 130- ge - CHINA 1930#HOY \n 131- shao - CHINA 1930#HOY \n 132- cuo - CHINA 1930#HOY\n'
            printf '\n 133- cek - HONG KONG \n 134- tsun - HONG KONG \n 135- fan - HONG KONG\n'
            printf '\n 136- yot - TAILÂNDIA \n 137- sen - TAILÂNDIA \n 138- wa - TAILÂNDIA \n 139- sok - TAILÂNDIA \n 140- khuep - TAILÂNDIA \n 141- nio - TAILÂNDIA \n 142- krabiat - TAILÂNDIA\n'
            printf '\n 143- dioptría - ÓPTICA\n'
            printf '\n 144- milla geográfica - GEOGRAFÍA ALEMANA\n'
            printf '\n 145- U - COMPUTACIÓN \n 146- HP - COMPUTACIÓN\n'
            printf '\n 147- paica - ATA \n 148- paica - PostScript - ATA \n 149- punto - ATA \n 150- punto - PostScript - ATA \n 151- px - ATA \n 152- twip - ATA \n'
            printf '\n 153- cicerón - DIDOT \n 154- punto - DIDOT \n'
            printf '\n 155- punto parisino - CALZADO EUROPEO\n'
            printf '\n 156- z - ASTRONOMÍA \n 157- pc - ASTRONOMÍA \n 158- año-luz - ASTRONOMÍA \n 159- au - ASTRONOMIA \n 160- minuto-luz - ASTRONOMIA \n 161- segundo-luz - ASTRONOMIA \n'
            printf '\n 162- microsegundo-luz - GRACE HOPPER \n 163- nanosegundo-luz - GRACE HOPPER \n 164- picosegundo-luz - GRACE HOPPER\n'
            printf '\n 165- L - NATURALES\n'
            printf '\n 166- iteru - EGIPTO \n 167- knet - EGIPTO \n 168- nbiw - EGIPTO \n 169- meh niswt - EGIPTO \n 170- meh nedjes - EGIPTO \n 171- remen - EGIPTO \n 172- djeser - EGIPTO \n 173- pedj-aa - EGIPTO \n 174- pedj-sheser - EGIPTO \n 175- amem - EGIPTO \n 176- deret - EGIPTO \n 177- shesep - EGIPTO \n 178- djeba - EGIPTO \n'
            printf '\n 179- schoinos - GRECIA \n 180- parasanges - GRECIA \n 181- dolichos - GRECIA \n 182- mílion - GRECIA \n 183- hippikon - GRECIA \n 184- diaulos - GRECIA \n 185- stadion - GRECIA \n 186- estadio olímpico - GRECIA \n 187- estadio ático - GRECIA \n 188- estadio ptolemaico - GRECIA \n 189- plethron - GRECIA \n 190- hamma - GRECIA \n 191- dekapous - GRECIA \n 192- akaina - GRECIA \n 193- kalamos - GRECIA \n 194- orgyia - GRECIA \n 195- diploun bēma - GRECIA \n 196- haploun bēma - GRECIA \n 197- pēchys - GRECIA \n 198- pygōn - GRECIA \n 199- pygmē - GRECIA \n 200- pous - GRECIA \n 201- spithamē - GRECIA \n 202- orthodōron - GRECIA \n 203- lichas - GRECIA \n 204- hemipodion - GRECIA \n 205- dichas - GRECIA \n 206- dōron - GRECIA \n 207- palaiste - GRECIA \n 208- kondylos - GRECIA \n 209- daktylos - GRECIA\n'
            printf '\n 210- schœnus - ROMA \n 211- leuga - ROMA \n 212- mille passus - ROMA \n 213- stadium - ROMA \n 214- actus - ROMA \n 215- decempada - ROMA \n 216- pertica - ROMA \n 217- passus - ROMA \n 218- pes sestertius - ROMA \n 219- gradus - ROMA \n 220- cubitus - ROMA \n 221- palmipes - ROMA \n 222- pes - ROMA \n 223- palmus major - ROMA \n 224- palmus - ROMA \n 225- uncia - ROMA \n 226- pollex - ROMA \n 227- digitus - ROMA\n'
            printf '\n 228- legua de por grado - ESPAÑA ANTIGUA \n 229- legua marina - ESPAÑA ANTIGUA \n 230- legua - ESPAÑA ANTIGUA \n 231- milla marina - ESPAÑA ANTIGUA \n 232- milla - ESPAÑA ANTIGUA \n 233- cuerda de Valencia - ESPAÑA ANTIGUA \n 234- cuerda - ESPAÑA ANTIGUA \n 235- estadal - ESPAÑA ANTIGUA \n 236- braza - ESPAÑA ANTIGUA \n 237- paso - ESPAÑA ANTIGUA \n 238- vara - ESPAÑA ANTIGUA \n 239- codo de ribera - ESPAÑA ANTIGUA \n 240- codo - ESPAÑA ANTIGUA \n 241- pie - ESPAÑA ANTIGUA \n 242- palmo - ESPAÑA ANTIGUA \n 243- coto - ESPAÑA ANTIGUA \n 244- pulgada - ESPAÑA ANTIGUA \n 245- linea - ESPAÑA ANTIGUA \n 246- punto - ESPAÑA ANTIGUA\n'
            printf '\n 247- braça - PORTUGAL ANTIGUO \n 248- toesa - PORTUGAL ANTIGUO \n 249- passo geométrico - PORTUGAL ANTIGUO \n 250- vara - PORTUGAL ANTIGUO \n 251- côvado - PORTUGAL ANTIGUO \n 252- pé - PORTUGAL ANTIGUO \n 253- palmo de craveira - PORTUGAL ANTIGUO \n 254- polegada - PORTUGAL ANTIGUO \n 255- linha - PORTUGAL ANTIGUO \n 256- ponto - PORTUGAL ANTIGUO\n'
            printf '\n 257- lieue commune - FRANCÉS ANTIGUO \n 258- lieue marine - FRANCÉS ANTIGUO \n 259- lieue de post - FRANCÉS ANTIGUO \n 260- lieue metrique - FRANCÉS ANTIGUO \n 261- arpent - FRANCÉS ANTIGUO \n 262- perche - FRANCÉS ANTIGUO \n 263- toise - FRANCÉS ANTIGUO \n 264- pied - FRANCÉS ANTIGUO \n 265- pouce - FRANCÉS ANTIGUO \n 266- línea - FRANCÉS ANTIGUO\n'
            printf '\n 267- milla - RUSIA ANTIGUA \n 268- verst - RUSIA ANTIGUA \n 269- mezhevaya verst - RUSIA ANTIGUA \n 270- kosaya sazhen - RUSIA ANTIGUA \n 271- sazhen - RUSIA ANTIGUA \n 272- makhovaya sazhen - RUSIA ANTIGUA \n 273- arshin - RUSIA ANTIGUA \n 274- lokot - RUSIA ANTIGUA \n 275- pie - RUSIA ANTIGUA \n 276- pyad - RUSIA ANTIGUA \n 277- vershok - RUSIA ANTIGUA \n 278- pulgada - RUSIA ANTIGUA \n 279- línea - RUSIA ANTIGUA\n'
            printf '\n 280- meile - PRUSIA \n 281- ruthe - PRUSIA \n 282- elle - PRUSIA \n 283- fuss - PRUSIA \n 284- zoll - PRUSIA \n 285- linie - PRUSIA\n'
            printf '\n 286- meile - AUSTRIA ANTIGUA \n 287- ruthe - AUSTRIA ANTIGUA \n 288- klafner - AUSTRIA ANTIGUA \n 289- fuss - AUSTRIA ANTIGUA \n 290- zoll - AUSTRIA ANTIGUA \n 291- linie - AUSTRIA ANTIGUA \n 292- punkt - AUSTRIA ANTIGUA\n'
            printf '\n 293- nymil - SUECIA ANTIGUA \n 294- milla - SUECIA ANTIGUA \n 295- fjärdingsväg - SUECIA ANTIGUA \n 296- rev anterior a 1855 - SUECIA ANTIGUA \n 297- rev posterior a 1855 - SUECIA ANTIGUA \n 298- stång - SUECIA ANTIGUA \n 299- famn - SUECIA ANTIGUA \n 300- aln - SUECIA ANTIGUA \n 301- fot - SUECIA ANTIGUA \n 302- kvarter - SUECIA ANTIGUA \n 303- tvärhand - SUECIA ANTIGUA \n 304- tum anterior a 1855 - SUECIA ANTIGUA \n 305- tum posterior a 1855 - SUECIA ANTIGUA \n 306- linje anterior a 1855 - SUECIA ANTIGUA \n 307- linje posterior a 1855 - SUECIA ANTIGUA\n'
            printf '\n 308- codo - BIBLIA \n 309- palmo - BIBLIA \n 310- tephach - BIBLIA \n 311- etzbah - BIBLIA\n'

            read -r -p $'\n¿A qué unidad quieres convertir los km? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                1)   printf '%s km\n' "$(calc "$n1" "n")" ;;
                2)   printf '%s hm\n' "$(calc "$n1" "n * 10")" ;;
                3)   printf '%s dam\n' "$(calc "$n1" "n * 100")" ;;
                4)   printf '%s m\n' "$(calc "$n1" "n * 1000")" ;;
                5)   printf '%s dm\n' "$(calc "$n1" "n * 10000")" ;;
                6)   printf '%s cm\n' "$(calc "$n1" "n * 100000")" ;;
                7)   printf '%s mm\n' "$(calc "$n1" "n * 1000000")" ;;
                8)   printf '%s mícron\n' "$(calc "$n1" "n * 1000000000")" ;;
                9)   printf '%s nm\n' "$(calc "$n1" "n * 1000000000000")" ;;
                10)  printf '%s Å\n' "$(calc "$n1" "n * 10000000000000")" ;;
                11)  printf '%s legua\n' "$(calc "$n1" "n / 10000 * 2071")" ;;
                12)  printf '%s mi\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                13)  printf '%s land\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                14)  printf '%s furlong\n' "$(calc "$n1" "n / 1000 * 4971")" ;;
                15)  printf '%s bolt\n' "$(calc "$n1" "n / 100 * 2734")" ;;
                16)  printf '%s chain\n' "$(calc "$n1" "n / 100 * 4971")" ;;
                17)  printf '%s pole\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                18)  printf '%s rd\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                19)  printf '%s perch\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                20)  printf '%s yd\n' "$(calc "$n1" "n * 1094")" ;;
                21)  printf '%s ft\n' "$(calc "$n1" "n * 3281")" ;;
                22)  printf '%s palmo\n' "$(calc "$n1" "n * 4374")" ;;
                23)  printf '%s hand\n' "$(calc "$n1" "n * 9843")" ;;
                24)  printf '%s in\n' "$(calc "$n1" "n * 39370")" ;;
                25)  printf '%s línea\n' "$(calc "$n1" "n * 472441")" ;;
                26)  printf '%s mil\n' "$(calc "$n1" "n * 39370079")" ;;
                27)  printf '%s micropulgada\n' "$(calc "$n1" "n * 39370078740")" ;;
                28)  printf '%s legua\n' "$(calc "$n1" "n / 10000 * 2071")" ;;
                29)  printf '%s mi\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                30)  printf '%s land\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                31)  printf '%s skein\n' "$(calc "$n1" "n / 1000 * 9113")" ;;
                32)  printf '%s bolt\n' "$(calc "$n1" "n / 100 * 2734")" ;;
                33)  printf '%s shackle\n' "$(calc "$n1" "n / 100 * 3645")" ;;
                34)  printf '%s furlong\n' "$(calc "$n1" "n / 1000 * 4971")" ;;
                35)  printf '%s corriente\n' "$(calc "$n1" "n / 100 * 4971")" ;;
                36)  printf '%s rope\n' "$(calc "$n1" "n * 164")" ;;
                37)  printf '%s pole\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                38)  printf '%s goad\n' "$(calc "$n1" "n / 10 * 7291")" ;;
                39)  printf '%s ell\n' "$(calc "$n1" "n / 10 * 8749")" ;;
                40)  printf '%s yd\n' "$(calc "$n1" "n * 1094")" ;;
                41)  printf '%s ritmo\n' "$(calc "$n1" "n * 1312")" ;;
                42)  printf '%s codo\n' "$(calc "$n1" "n * 2187")" ;;
                43)  printf '%s ft\n' "$(calc "$n1" "n * 3281")" ;;
                44)  printf '%s palmo\n' "$(calc "$n1" "n * 4374")" ;;
                45)  printf '%s nail\n' "$(calc "$n1" "n * 4374")" ;;
                46)  printf '%s shaftment\n' "$(calc "$n1" "n * 6562")" ;;
                47)  printf '%s hd\n' "$(calc "$n1" "n * 9843")" ;;
                48)  printf '%s plm\n' "$(calc "$n1" "n * 13123")" ;;
                49)  printf '%s in\n' "$(calc "$n1" "n * 39370")" ;;
                50)  printf '%s finger\n' "$(calc "$n1" "n * 44994")" ;;
                51)  printf '%s digitus\n' "$(calc "$n1" "n * 52494")" ;;
                52)  printf '%s granos de cebada\n' "$(calc "$n1" "n * 118110")" ;;
                53)  printf '%s semillas de amapola\n' "$(calc "$n1" "n * 472441")" ;;
                54)  printf '%s línea\n' "$(calc "$n1" "n * 472441")" ;;
                55)  printf '%s botón\n' "$(calc "$n1" "n * 472441")" ;;
                56)  printf '%s calibre\n' "$(calc "$n1" "n * 3937015")" ;;
                57)  printf '%s thou\n' "$(calc "$n1" "n * 39370147")" ;;
                58)  printf '%s mil\n' "$(calc "$n1" "n * 39370147")" ;;
                59)  printf '%s furlong\n' "$(calc "$n1" "n / 1000 * 4971")" ;;
                60)  printf '%s corrente de ramsden - engenharia\n' "$(calc "$n1" "n / 100 * 3281")" ;;
                61)  printf '%s corrente de gunter - agrimensor\n' "$(calc "$n1" "n / 100 * 4971")" ;;
                62)  printf '%s corrente de gurley\n' "$(calc "$n1" "n / 100 * 9942")" ;;
                63)  printf '%s pole de gunter\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                64)  printf '%s yard de gunter\n' "$(calc "$n1" "n * 1094")" ;;
                65)  printf '%s link de ramsden\n' "$(calc "$n1" "n * 3281")" ;;
                66)  printf '%s link de gunter\n' "$(calc "$n1" "n * 4971")" ;;
                67)  printf '%s link de gurley\n' "$(calc "$n1" "n * 4971")" ;;
                68)  printf '%s pé de gunter\n' "$(calc "$n1" "n * 3281")" ;;
                69)  printf '%s naut.leg\n' "$(calc "$n1" "n / 100 * 18")" ;;
                70)  printf '%s naut.mi\n' "$(calc "$n1" "n / 100 * 54")" ;;
                71)  printf '%s cbl\n' "$(calc "$n1" "n / 10 * 54")" ;;
                72)  printf '%s fath\n' "$(calc "$n1" "n / 10 * 5468")" ;;
                73)  printf '%s milha marítima norte-americana\n' "$(calc "$n1" "n / 10000 * 5396")" ;;
                74)  printf '%s cabo norte-americano\n' "$(calc "$n1" "n / 1000 * 4557")" ;;
                75)  printf '%s fath\n' "$(calc "$n1" "n / 10 * 5468")" ;;
                76)  printf '%s mira do almirantado\n' "$(calc "$n1" "n / 10000 * 5396")" ;;
                77)  printf '%s cabo do almirantado\n' "$(calc "$n1" "n / 1000 * 5396")" ;;
                78)  printf '%s cuadra da Argentina\n' "$(calc "$n1" "n / 1000 * 7698")" ;;
                79)  printf '%s cuadra da Bolívia\n' "$(calc "$n1" "n * 10")" ;;
                80)  printf '%s cuadra do Chile\n' "$(calc "$n1" "n / 1000 * 7975")" ;;
                81)  printf '%s cuadra da Colômbia\n' "$(calc "$n1" "n / 10 * 125")" ;;
                82)  printf '%s cuadra do Equador\n' "$(calc "$n1" "n / 10 * 119")" ;;
                83)  printf '%s cuadra da Nicarágua\n' "$(calc "$n1" "n / 10 * 119")" ;;
                84)  printf '%s cuadra do Paraguai\n' "$(calc "$n1" "n / 100 * 1154")" ;;
                85)  printf '%s cuadra do Uruguai\n' "$(calc "$n1" "n / 100 * 1164")" ;;
                86)  printf '%s vara da Argentina\n' "$(calc "$n1" "n * 1155")" ;;
                87)  printf '%s vara do Brasil\n' "$(calc "$n1" "n / 10 * 9091")" ;;
                88)  printf '%s vara do Chile\n' "$(calc "$n1" "n * 1196")" ;;
                89)  printf '%s vara da Colômbia\n' "$(calc "$n1" "n * 1250")" ;;
                90)  printf '%s vara da Costa Rica\n' "$(calc "$n1" "n * 1196")" ;;
                91)  printf '%s vara de Cuba\n' "$(calc "$n1" "n * 1179")" ;;
                92)  printf '%s vara da República Dominicana\n' "$(calc "$n1" "n * 1196")" ;;
                93)  printf '%s vara do Equador\n' "$(calc "$n1" "n * 1190")" ;;
                94)  printf '%s vara de El Salvador\n' "$(calc "$n1" "n * 1193")" ;;
                95)  printf '%s vara da Guatemala\n' "$(calc "$n1" "n * 1190")" ;;
                96)  printf '%s vara de Honduras\n' "$(calc "$n1" "n * 1198")" ;;
                97)  printf '%s vara do México\n' "$(calc "$n1" "n * 1193")" ;;
                98)  printf '%s vara da Nicarágua\n' "$(calc "$n1" "n * 1190")" ;;
                99)  printf '%s vara do Panamá\n' "$(calc "$n1" "n * 1250")" ;;
                100) printf '%s vara do Paraguai\n' "$(calc "$n1" "n * 1151")" ;;
                101) printf '%s vara do Peru - peruano\n' "$(calc "$n1" "n * 1193")" ;;
                102) printf '%s vara do Peru - espanhol\n' "$(calc "$n1" "n * 1196")" ;;
                103) printf '%s vara do Uruguai\n' "$(calc "$n1" "n * 1164")" ;;
                104) printf '%s vara de São Tomé e Príncipe\n' "$(calc "$n1" "n * 1190")" ;;
                105) printf '%s vara da Venezuela\n' "$(calc "$n1" "n * 1196")" ;;
                106) printf '%s ri\n' "$(calc "$n1" "n / 10000 * 2546")" ;;
                107) printf '%s cho\n' "$(calc "$n1" "n / 1000 * 9167")" ;;
                108) printf '%s jo\n' "$(calc "$n1" "n * 330")" ;;
                109) printf '%s hiro\n' "$(calc "$n1" "n * 550")" ;;
                110) printf '%s ken\n' "$(calc "$n1" "n * 550")" ;;
                111) printf '%s shaku\n' "$(calc "$n1" "n * 3300")" ;;
                112) printf '%s sun\n' "$(calc "$n1" "n * 33000")" ;;
                113) printf '%s bu\n' "$(calc "$n1" "n * 330000")" ;;
                114) printf '%s rin\n' "$(calc "$n1" "n * 3300000")" ;;
                115) printf '%s mo\n' "$(calc "$n1" "n * 33000000")" ;;
                116) printf '%s li\n' "$(calc "$n1" "n / 10 * 1736")" ;;
                117) printf '%s yin\n' "$(calc "$n1" "n / 100 * 3125")" ;;
                118) printf '%s zhang\n' "$(calc "$n1" "n / 10 * 3125")" ;;
                119) printf '%s bu\n' "$(calc "$n1" "n * 625")" ;;
                120) printf '%s chi\n' "$(calc "$n1" "n * 3125")" ;;
                121) printf '%s cun\n' "$(calc "$n1" "n * 31250")" ;;
                122) printf '%s fen\n' "$(calc "$n1" "n * 312500")" ;;
                123) printf '%s li2\n' "$(calc "$n1" "n * 3125000")" ;;
                124) printf '%s hao\n' "$(calc "$n1" "n * 31250000")" ;;
                125) printf '%s si\n' "$(calc "$n1" "n * 312500000")" ;;
                126) printf '%s hu\n' "$(calc "$n1" "n * 3125000000")" ;;
                127) printf '%s li\n' "$(calc "$n1" "n * 2")" ;;
                128) printf '%s dou\n' "$(calc "$n1" "n * 30")" ;;
                129) printf '%s sheng\n' "$(calc "$n1" "n * 300")" ;;
                130) printf '%s ge\n' "$(calc "$n1" "n * 3000")" ;;
                131) printf '%s shao\n' "$(calc "$n1" "n * 30000")" ;;
                132) printf '%s cuo\n' "$(calc "$n1" "n * 300000")" ;;
                133) printf '%s cek\n' "$(calc "$n1" "n * 3000000")" ;;
                134) printf '%s tsun\n' "$(calc "$n1" "n * 30000000")" ;;
                135) printf '%s fan\n' "$(calc "$n1" "n * 300000000")" ;;
                136) printf '%s yot\n' "$(calc "$n1" "n / 10000 * 625")" ;;
                137) printf '%s sen\n' "$(calc "$n1" "n * 25")" ;;
                138) printf '%s wa\n' "$(calc "$n1" "n * 500")" ;;
                139) printf '%s sok\n' "$(calc "$n1" "n * 2000")" ;;
                140) printf '%s khuep\n' "$(calc "$n1" "n * 4000")" ;;
                141) printf '%s nio\n' "$(calc "$n1" "n * 48000")" ;;
                142) printf '%s krabiat\n' "$(calc "$n1" "n * 192000")" ;;
                143) printf '%s dioptria\n' "$(calc "$n1" "n / 1000")" ;;
                144) printf '%s milha geográfica\n' "$(calc "$n1" "n / 10000 * 1348")" ;;
                145) printf '%s U\n' "$(calc "$n1" "n * 22497")" ;;
                146) printf '%s HP\n' "$(calc "$n1" "n * 196850")" ;;
                147) printf '%s paica\n' "$(calc "$n1" "n * 236220")" ;;
                148) printf '%s paica - PostScript\n' "$(calc "$n1" "n * 236220")" ;;
                149) printf '%s ponto\n' "$(calc "$n1" "n * 2834646")" ;;
                150) printf '%s ponto - PostScript\n' "$(calc "$n1" "n * 2834646")" ;;
                151) printf '%s px\n' "$(calc "$n1" "n * 3779528")" ;;
                152) printf '%s twip\n' "$(calc "$n1" "n * 56692913")" ;;
                153) printf '%s cícero Didot\n' "$(calc "$n1" "n * 221648")" ;;
                154) printf '%s ponto Didot\n' "$(calc "$n1" "n * 2659776")" ;;
                155) printf '%s ponto parisiense\n' "$(calc "$n1" "n * 150000")" ;;
                156) printf '%s z\n' "$(calc "$n1" "n / 1e27 * 7676")" ;;
                157) printf '%s pc\n' "$(calc "$n1" "n / 1e17 * 3241")" ;;
                158) printf '%s ano-luz\n' "$(calc "$n1" "n / 1e16 * 1057")" ;;
                159) printf '%s au\n' "$(calc "$n1" "n / 1e12 * 6685")" ;;
                160) printf '%s minuto-luz\n' "$(calc "$n1" "n / 1e11 * 5559")" ;;
                161) printf '%s segundo-luz\n' "$(calc "$n1" "n / 1000000000 * 3336")" ;;
                162) printf '%s microssegundo-luz\n' "$(calc "$n1" "n * 3336")" ;;
                163) printf '%s nanossegundo-luz\n' "$(calc "$n1" "n * 3336")" ;;
                164) printf '%s picossegundo-luz\n' "$(calc "$n1" "n * 3335641")" ;;
                165) printf '%s L\n' "$(calc "$n1" "n / 1e40 * 6187")" ;;
                166) printf '%s iteru\n' "$(calc "$n1" "n / 100000 * 9524")" ;;
                167) printf '%s knet\n' "$(calc "$n1" "n / 100 * 1905")" ;;
                168) printf '%s nbiw\n' "$(calc "$n1" "n * 1778")" ;;
                169) printf '%s meh niswt\n' "$(calc "$n1" "n * 1905")" ;;
                170) printf '%s meh nedjes\n' "$(calc "$n1" "n * 2222")" ;;
                171) printf '%s remen\n' "$(calc "$n1" "n * 2667")" ;;
                172) printf '%s djeser\n' "$(calc "$n1" "n * 3333")" ;;
                173) printf '%s pedj-aa\n' "$(calc "$n1" "n * 3810")" ;;
                174) printf '%s pedj-sheser\n' "$(calc "$n1" "n * 4444")" ;;
                175) printf '%s amem\n' "$(calc "$n1" "n * 8889")" ;;
                176) printf '%s deret\n' "$(calc "$n1" "n * 10667")" ;;
                177) printf '%s shesep\n' "$(calc "$n1" "n * 13333")" ;;
                178) printf '%s djeba\n' "$(calc "$n1" "n * 53333")" ;;
                179) printf '%s schoinos\n' "$(calc "$n1" "n / 10000 * 1349")" ;;
                180) printf '%s parasanges\n' "$(calc "$n1" "n / 10000 * 1799")" ;;
                181) printf '%s dolichos\n' "$(calc "$n1" "n / 10000 * 4498")" ;;
                182) printf '%s mílion\n' "$(calc "$n1" "n / 10000 * 6747")" ;;
                183) printf '%s hippikon\n' "$(calc "$n1" "n / 1000 * 1349")" ;;
                184) printf '%s diaulos\n' "$(calc "$n1" "n / 1000 * 2699")" ;;
                185) printf '%s stadion\n' "$(calc "$n1" "n / 1000 * 5397")" ;;
                186) printf '%s estadio olímpico\n' "$(calc "$n1" "n / 1000 * 5201")" ;;
                187) printf '%s estadio ático\n' "$(calc "$n1" "n / 1000 * 5406")" ;;
                188) printf '%s estadio ptolemaico\n' "$(calc "$n1" "n / 1000 * 5405")" ;;
                189) printf '%s plethron\n' "$(calc "$n1" "n / 100 * 3238")" ;;
                190) printf '%s hamma\n' "$(calc "$n1" "n / 100 * 5397")" ;;
                191) printf '%s dekapous\n' "$(calc "$n1" "n / 10 * 3238")" ;;
                192) printf '%s akaina\n' "$(calc "$n1" "n / 10 * 3238")" ;;
                193) printf '%s kalamos\n' "$(calc "$n1" "n / 10 * 3238")" ;;
                194) printf '%s orgya\n' "$(calc "$n1" "n / 10 * 5397")" ;;
                195) printf '%s diploun bēma\n' "$(calc "$n1" "n / 10 * 6477")" ;;
                196) printf '%s haploun bēma\n' "$(calc "$n1" "n * 1295")" ;;
                197) printf '%s pēchys\n' "$(calc "$n1" "n * 2159")" ;;
                198) printf '%s pygōn\n' "$(calc "$n1" "n * 2591")" ;;
                199) printf '%s pygmē\n' "$(calc "$n1" "n * 2879")" ;;
                200) printf '%s pous\n' "$(calc "$n1" "n * 3238")" ;;
                201) printf '%s spithamē\n' "$(calc "$n1" "n * 4318")" ;;
                202) printf '%s orthodōron\n' "$(calc "$n1" "n * 4710")" ;;
                203) printf '%s lichas\n' "$(calc "$n1" "n * 5181")" ;;
                204) printf '%s hemipodion\n' "$(calc "$n1" "n * 6477")" ;;
                205) printf '%s dichas\n' "$(calc "$n1" "n * 6477")" ;;
                206) printf '%s dōron\n' "$(calc "$n1" "n * 12953")" ;;
                207) printf '%s palaiste\n' "$(calc "$n1" "n * 12953")" ;;
                208) printf '%s kondylos\n' "$(calc "$n1" "n * 25907")" ;;
                209) printf '%s daktylos\n' "$(calc "$n1" "n * 51813")" ;;
                210) printf '%s schœnus\n' "$(calc "$n1" "n / 10000 * 1689")" ;;
                211) printf '%s leuga\n' "$(calc "$n1" "n / 10000 * 4505")" ;;
                212) printf '%s mille passus\n' "$(calc "$n1" "n / 10000 * 6757")" ;;
                213) printf '%s stadium\n' "$(calc "$n1" "n / 1000 * 5405")" ;;
                214) printf '%s actus\n' "$(calc "$n1" "n / 100 * 2815")" ;;
                215) printf '%s decempada\n' "$(calc "$n1" "n / 10 * 3378")" ;;
                216) printf '%s pertica\n' "$(calc "$n1" "n / 10 * 3378")" ;;
                217) printf '%s passus\n' "$(calc "$n1" "n / 10 * 6757")" ;;
                218) printf '%s pes sestertius\n' "$(calc "$n1" "n * 1351")" ;;
                219) printf '%s gradus\n' "$(calc "$n1" "n * 1351")" ;;
                220) printf '%s cubitus\n' "$(calc "$n1" "n * 2252")" ;;
                221) printf '%s palmipes\n' "$(calc "$n1" "n * 2703")" ;;
                222) printf '%s pes\n' "$(calc "$n1" "n * 3378")" ;;
                223) printf '%s palmus major\n' "$(calc "$n1" "n * 4505")" ;;
                224) printf '%s palmus\n' "$(calc "$n1" "n * 13514")" ;;
                225) printf '%s uncia\n' "$(calc "$n1" "n * 40541")" ;;
                226) printf '%s pollex\n' "$(calc "$n1" "n * 40541")" ;;
                227) printf '%s digitus\n' "$(calc "$n1" "n * 54054")" ;;
                228) printf '%s legua de por grado\n' "$(calc "$n1" "n / 10000 * 1495")" ;;
                229) printf '%s legua marina\n' "$(calc "$n1" "n / 10000 * 1794")" ;;
                230) printf '%s legua\n' "$(calc "$n1" "n / 10000 * 2393")" ;;
                231) printf '%s milla marina\n' "$(calc "$n1" "n / 10000 * 5383")" ;;
                232) printf '%s milla\n' "$(calc "$n1" "n / 10000 * 7178")" ;;
                233) printf '%s cuerda de Valencia\n' "$(calc "$n1" "n / 100 * 2991")" ;;
                234) printf '%s cuerda\n' "$(calc "$n1" "n * 145")" ;;
                235) printf '%s estadal\n' "$(calc "$n1" "n / 10 * 2991")" ;;
                236) printf '%s braza\n' "$(calc "$n1" "n / 10 * 2991 * 2")" ;;
                237) printf '%s paso\n' "$(calc "$n1" "n / 10 * 7178")" ;;
                238) printf '%s vara\n' "$(calc "$n1" "n * 1196")" ;;
                239) printf '%s codo de ribera\n' "$(calc "$n1" "n * 1794")" ;;
                240) printf '%s codo\n' "$(calc "$n1" "n * 2393")" ;;
                241) printf '%s pie\n' "$(calc "$n1" "n * 3589")" ;;
                242) printf '%s palmo\n' "$(calc "$n1" "n * 4785")" ;;
                243) printf '%s coto\n' "$(calc "$n1" "n * 9570")" ;;
                244) printf '%s pulgada\n' "$(calc "$n1" "n * 43067")" ;;
                245) printf '%s linea\n' "$(calc "$n1" "n * 516805")" ;;
                246) printf '%s punto\n' "$(calc "$n1" "n * 6201662")" ;;
                247) printf '%s braça\n' "$(calc "$n1" "n / 10 * 4545")" ;;
                248) printf '%s toesa\n' "$(calc "$n1" "n / 10 * 7576")" ;;
                249) printf '%s passo geométrico\n' "$(calc "$n1" "n / 10 * 6061")" ;;
                250) printf '%s vara\n' "$(calc "$n1" "n / 10 * 9091")" ;;
                251) printf '%s côvado\n' "$(calc "$n1" "n * 1515")" ;;
                252) printf '%s pé\n' "$(calc "$n1" "n * 1515 * 2")" ;;
                253) printf '%s palmo de craveira\n' "$(calc "$n1" "n * 1515 * 3")" ;;
                254) printf '%s polegada\n' "$(calc "$n1" "n * 36364")" ;;
                255) printf '%s linha\n' "$(calc "$n1" "n * 436364")" ;;
                256) printf '%s ponto\n' "$(calc "$n1" "n * 5236364")" ;;
                257) printf '%s lieue commune\n' "$(calc "$n1" "n / 10000 * 2246")" ;;
                258) printf '%s lieue marine\n' "$(calc "$n1" "n / 10000 * 2252")" ;;
                259) printf '%s lieue de post\n' "$(calc "$n1" "n / 10000 * 2565")" ;;
                260) printf '%s lieue metrique\n' "$(calc "$n1" "n / 100 * 25")" ;;
                261) printf '%s arpent\n' "$(calc "$n1" "n / 10 * 171")" ;;
                262) printf '%s perche\n' "$(calc "$n1" "n * 171")" ;;
                263) printf '%s toise\n' "$(calc "$n1" "n / 10 * 5131")" ;;
                264) printf '%s pied\n' "$(calc "$n1" "n * 3078")" ;;
                265) printf '%s pouce\n' "$(calc "$n1" "n * 36941")" ;;
                266) printf '%s línea\n' "$(calc "$n1" "n * 443295")" ;;
                267) printf '%s milla\n' "$(calc "$n1" "n / 10000 * 1339")" ;;
                268) printf '%s verst\n' "$(calc "$n1" "n / 10000 * 9374")" ;;
                269) printf '%s mezhevaya verst\n' "$(calc "$n1" "n / 10000 * 4687")" ;;
                270) printf '%s kosaya sazhen\n' "$(calc "$n1" "n / 10 * 4032")" ;;
                271) printf '%s sazhen\n' "$(calc "$n1" "n / 10 * 4687")" ;;
                272) printf '%s makhovaya sazhen\n' "$(calc "$n1" "n / 10 * 5682")" ;;
                273) printf '%s arshin\n' "$(calc "$n1" "n * 1406")" ;;
                274) printf '%s lokot\n' "$(calc "$n1" "n * 2381")" ;;
                275) printf '%s pie\n' "$(calc "$n1" "n * 3281")" ;;
                276) printf '%s pyad\n' "$(calc "$n1" "n * 5624")" ;;
                277) printf '%s vershok\n' "$(calc "$n1" "n * 22497")" ;;
                278) printf '%s pulgada\n' "$(calc "$n1" "n * 39370")" ;;
                279) printf '%s línea\n' "$(calc "$n1" "n * 393701")" ;;
                280) printf '%s meile\n' "$(calc "$n1" "n / 10000 * 1328")" ;;
                281) printf '%s ruthe\n' "$(calc "$n1" "n / 10 * 2655")" ;;
                282) printf '%s elle\n' "$(calc "$n1" "n * 1499")" ;;
                283) printf '%s fuss\n' "$(calc "$n1" "n * 3186")" ;;
                284) printf '%s zoll\n' "$(calc "$n1" "n * 38233")" ;;
                285) printf '%s linie\n' "$(calc "$n1" "n * 458793")" ;;
                286) printf '%s meile\n' "$(calc "$n1" "n / 10000 * 1318")" ;;
                287) printf '%s ruthe\n' "$(calc "$n1" "n / 10 * 2636")" ;;
                288) printf '%s klafner\n' "$(calc "$n1" "n / 10 * 5273")" ;;
                289) printf '%s fuss\n' "$(calc "$n1" "n * 3164")" ;;
                290) printf '%s zoll\n' "$(calc "$n1" "n * 37965")" ;;
                291) printf '%s linie\n' "$(calc "$n1" "n * 455581")" ;;
                292) printf '%s punkt\n' "$(calc "$n1" "n * 5466970")" ;;
                293) printf '%s nymil\n' "$(calc "$n1" "n / 10")" ;;
                294) printf '%s milla\n' "$(calc "$n1" "n / 100000 * 9356")" ;;
                295) printf '%s fjärdingsväg\n' "$(calc "$n1" "n / 10000 * 3742")" ;;
                296) printf '%s rev anterior a 1855\n' "$(calc "$n1" "n / 100 * 2105")" ;;
                297) printf '%s rev posterior a 1855\n' "$(calc "$n1" "n / 100 * 3368")" ;;
                298) printf '%s stång\n' "$(calc "$n1" "n / 10 * 2105")" ;;
                299) printf '%s famn\n' "$(calc "$n1" "n / 10 * 5614")" ;;
                300) printf '%s aln\n' "$(calc "$n1" "n * 1684")" ;;
                301) printf '%s fot\n' "$(calc "$n1" "n * 3368")" ;;
                302) printf '%s kvarter\n' "$(calc "$n1" "n * 6736")" ;;
                303) printf '%s tvärhand\n' "$(calc "$n1" "n * 10104")" ;;
                304) printf '%s tum anterior a 1855\n' "$(calc "$n1" "n * 40418")" ;;
                305) printf '%s tum posterior a 1855\n' "$(calc "$n1" "n * 33681")" ;;
                306) printf '%s linje anterior a 1855\n' "$(calc "$n1" "n * 485012")" ;;
                307) printf '%s linje posterior a 1855\n' "$(calc "$n1" "n * 404176")" ;;
                308) printf '%s codo\n' "$(calc "$n1" "n * 2187")" ;;
                309) printf '%s palmo\n' "$(calc "$n1" "n * 4374")" ;;
                310) printf '%s tephach\n' "$(calc "$n1" "n * 13123")" ;;
                311) printf '%s etzbah\n' "$(calc "$n1" "n * 52493")" ;;
                *)   printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n' ;;
            esac
            printf '¡CATEC le agradece tu consulta!\n'
            ;;

        4)
            read -r -p 'Ingrese un valor en kg: ' n1
            printf '\nOpciones de conversión:\n'
            printf '\n 1- kT = Quilotonne (t) - COMÚN \n 2- T = Tonne (t) - COMÚN \n 3- kg = Quilogramo (kg) - COMÚN \n 4- g = Gramo (g) - COMÚN \n 5- cg = Centigramo (cg) - COMÚN \n 6- mg = Miligramo (mg) - COMÚN \n 7- mcg = Microgramo (mcg) - COMÚN \n 8- N = Newton (N) - COMÚN \n 9- kN = Quilonewton (kN) - COMÚN \n 10- ct = Quilate (ct) - COMÚN \n 11- centner métrico = Centner métrico - COMÚN \n 12- quintal métrico = Quintal métrico - COMÚN \n 13- amu = Unidad de masa atómica (amu) - COMÚN \n 14- M = Masa molar (M) - COMÚN\n'
            printf '\n 15- lb = Libra (lb) - APOTHECARIES \n 16- onza = Onza (oz) - APOTHECARIES \n 17- dracma = Dracma (dr) - APOTHECARIES \n 18- escrúpulo = Escrúpulo (scr) - APOTHECARIES \n 19- grano = Grano (gr) - APOTHECARIES\n'
            printf '\n 20- lb = Libra (lb) - TROY \n 21- ozt = Onza troy (ozt) - TROY \n 22- dwt = Pennyweight (dwt) - TROY \n 23- ct = Quilate (ct) - TROY \n 24- grano = Grano (gr) - TROY \n 25- mite = Mite (mite) - TROY \n 26- doite = Doite (doit) - TROY\n'
            printf '\n 27- T larga INGLATERRA = Tonelada larga (T larga) - AVOIRDUPOIS \n 28- T corta EE. UU. = Tonelada corta (T corta) - AVOIRDUPOIS \n 29- klb Masa = Quilolibra (klb) - AVOIRDUPOIS \n 30- quintal largo REINO UNIDO = Quintal largo (quintal largo) - AVOIRDUPOIS \n 31- centner británico = Centner británico - AVOIRDUPOIS \n 32- quintal corto EE. UU. = Quintal corto (quintal corto) - AVOIRDUPOIS \n 33- st = Stone (st) - AVOIRDUPOIS \n 34- lb = Libra (lb) - AVOIRDUPOIS \n 35- oz = Onza (oz) - AVOIRDUPOIS \n 36- dr = Dracma (dr) - AVOIRDUPOIS \n 37- gr = Grano (gr) - AVOIRDUPOIS\n'
            printf '\n 38- @ = Arroba (@) - PORTUGAL \n 39- T = Tonelada (T) - PORTUGAL \n 40- quintal = Quintal (quintal) - PORTUGAL \n 41- arrátel = Arrátel (arrátel) - PORTUGAL \n 42- quarta = Quarta (quarta) - PORTUGAL \n 43- onça = Onça (onça) - PORTUGAL \n 44- oitava = Oitava (oitava) - PORTUGAL \n 45- escrópulo = Escrópulo (escrópulo) - PORTUGAL \n 46- grão = Grão (grão) - PORTUGAL\n'
            printf '\n 47- T = Tonelada (T) - ESPAÑA \n 48- alqueire de trigo = Alqueire de trigo (alqueire de trigo) - ESPAÑA \n 49- alqueire de centeno = Alqueire de centeno (alqueire de centeno) - ESPAÑA \n 50- alqueire de cebada = Alqueire de cebada (alqueire de cebada) - ESPAÑA \n 51- quintal = Quintal (quintal) - ESPAÑA \n 52- @ = Arroba (@) - ESPAÑA \n 53- £ = Libra (£) - ESPAÑA \n 54- marco = Marco (marco) - ESPAÑA \n 55- cuarterón = Cuarterón (cuarterón) - ESPAÑA \n 56- onza = Onza (onza) - ESPAÑA \n 57- octava = Octava (octava) - ESPAÑA \n 58- adame = Adame (adame) - ESPAÑA \n 59- grano = Grano (grano) - ESPAÑA\n'
            printf '\n 60- quintal = Quintal (quintal) - FRANCIA \n 61- £ = Libra (£) - FRANCIA\n'
            printf '\n 62- berkovets = Berkovets (berkovets) - RUSIA \n 63- pud = Pud (pud) - RUSIA \n 64- £ = Libra (£) - RUSIA \n 65- lot = Lot (lot) - RUSIA \n 66- zolotnik = Zolotnik (zolotnik) - RUSIA \n 67- dolya = Dolya (dolya) - RUSIA\n'
            printf '\n 68- schiffspfund = Schiffspfund (schiffspfund) - PRUSIA \n 69- doppelzentner = Doppelzentner (doppelzentner) - PRUSIA \n 70- zentner = Zentner (zentner) - PRUSIA \n 71- stain = Stain (stain) - PRUSIA \n 72- pfund = Pfund (pfund) - PRUSIA \n 73- mark = Mark (mark) - PRUSIA \n 74- unze = Unze (unze) - PRUSIA \n 75- loth = Loth (loth) - PRUSIA \n 76- quentchen = Quentchen (quentchen) - PRUSIA \n 77- quint = Quint (quint) - PRUSIA \n 78- pfennig = Pfennig (pfennig) - PRUSIA \n 79- gran = Gran (gran) - PRUSIA\n'
            printf '\n 80- kauch = Kauch (kauch) - AUSTRIA \n 81- saum = Saum (saum) - AUSTRIA \n 82- zentner = Zentner (zentner) - AUSTRIA \n 83- stain = Stain (stain) - AUSTRIA \n 84- pfund = Pfund (pfund) - AUSTRIA \n 85- mark = Mark (mark) - AUSTRIA \n 86- vierding = Vierding (vierding) - AUSTRIA \n 87- unze = Unze (unze) - AUSTRIA \n 88- loth = Loth (loth) - AUSTRIA \n 89- quentchen = Quentchen (quentchen) - AUSTRIA \n 90- denzt = Denzt (denzt) - AUSTRIA\n'
            printf '\n 91- skeppspund = Skeppspund (skeppspund) - SUECIA \n 92- lispund = Lispund (lispund) - SUECIA \n 93- bismerpund = Bismerpund (bismerpund) - SUECIA \n 94- skålpund = Skålpund (skålpund) - SUECIA \n 95- mark = Mark (mark) - SUECIA \n 96- ort = Ort (ort) - SUECIA\n'
            printf '\n 97- jin = Jin (jin) - CHINA 1915#1930 \n 98- liang = Liang (liang) - CHINA 1915#1930 \n 99- qian = Qian (qian) - CHINA 1915#1930 \n 100- fen = Fen (fen) - CHINA 1915#1930 \n 101- li = Li (li) - CHINA 1915#1930 \n 102- hao = Hao (hao) - CHINA 1915#1930\n'
            printf '\n 103- dan = Dan (dan) - CHINA 1930#1959 \n 104- jin = Jin (jin) - CHINA 1930#1959 \n 105- liang = Liang (liang) - CHINA 1930#1959 \n 106- qian = Qian (qian) - CHINA 1930#1959 \n 107- fen = Fen (fen) - CHINA 1930#1959 \n 108- li = Li (li) - CHINA 1930#1959 \n 109- hao = Hao (hao) - CHINA 1930#1959 \n 110- si = Si (si) - CHINA 1930#1959\n'
            printf '\n 111- dan = Dan (dan) - CHINA 1959#HOY \n 112- jin = Jin (jin) - CHINA 1959#HOY \n 113- liang = Liang (liang) - CHINA 1959#HOY \n 114- qian = Qian (qian) - CHINA 1959#HOY \n 115- fen = Fen (fen) - CHINA 1959#HOY \n 116- li = Li (li) - CHINA 1959#HOY \n 117- hao = Hao (hao) - CHINA 1959#HOY \n 118- si = Si (si) - CHINA 1959#HOY \n 119- hu = Hu (hu) - CHINA 1959#HOY\n'
            printf '\n 120- T corta - EEUU \n 121- lb = Libra (lb) - EEUU \n 122- oz = Onza (oz) - EEUU\n'
            printf '\n 123- picul - HONG KONG \n 124- catty - HONG KONG \n 125- tael - HONG KONG \n 126- mace - HONG KONG \n 127- candareen - HONG KONG \n 128- tael troy - HONG KONG \n 129- mace troy - HONG KONG \n 130- candareen troy - HONG KONG\n'
            printf '\n 131- kan - JAPÓN \n 132- kin - JAPÓN \n 133- nyakume - JAPÓN \n 134- monnme - JAPÓN \n 135- fun - JAPÓN\n'
            printf '\n 136- candy - INDIA \n 137- maund - INDIA \n 138- dhurra - INDIA \n 139- halk - INDIA \n 140- sèr - INDIA \n 141- powa - INDIA \n 142- chittak - INDIA \n 143- parah - INDIA \n 144- tank - INDIA \n 145- tolä - INDIA \n 146- māshā - INDIA \n 147- rattī - INDIA \n'
            printf '\n 148- hap - TAILÂNDIA \n 149- chang - TAILÂNDIA \n 150- tamlueng - TAILÂNDIA \n 151- baht - TAILÂNDIA \n 152- baht oro - TAILÂNDIA \n 153- mayon - TAILÂNDIA \n 154- salueng - TAILÂNDIA \n 155- fueang - TAILÂNDIA \n 156- seek - TAILÂNDIA \n 157- siao - TAILÂNDIA \n 158- ath - TAILÂNDIA \n 159- solos - TAILÂNDIA \n 160- bia - TAILÂNDIA\n'
            printf '\n 161- £ - ROMA \n 162- onza - ROMA \n 163- semionza - ROMA \n 164- duella - ROMA \n 165- sicílico - ROMA \n 166- sextula - ROMA \n 167- dracma - ROMA \n 168- semisextula - ROMA \n 169- escrúpulo - ROMA \n 170- óbolo - ROMA \n 171- síliqua - ROMA \n 172- deunx - ROMA \n 173- dextans - ROMA \n 174- dodrans - ROMA \n 175- bes - ROMA \n 176- septunx - ROMA \n 177- semisse - ROMA \n 178- quincunx - ROMA \n 179- triente - ROMA \n 180- quadrante - ROMA \n 181- terúncio - ROMA \n 182- sextante - ROMA \n 183- sescúncia - ROMA\n'
            printf '\n 184- talento - GRECIA EGINÉTICO \n 185- mina - GRECIA EGINÉTICO \n 186- decadracma - GRECIA EGINÉTICO \n 187- tetradracma - GRECIA EGINÉTICO \n 188- didracma - GRECIA EGINÉTICO \n 189- estáter - GRECIA EGINÉTICO \n 190- dracma - GRECIA EGINÉTICO \n 191- tetróbolo - GRECIA EGINÉTICO \n 192- trióbolo - GRECIA EGINÉTICO \n 193- dióbolo - GRECIA EGINÉTICO \n 194- óbolo - GRECIA EGINÉTICO \n 195- tritartemorion - GRECIA EGINÉTICO \n 196- hemióbolo - GRECIA EGINÉTICO \n 197- trihemitetartemorion - GRECIA EGINÉTICO \n 198- tetartemorion - GRECIA EGINÉTICO \n 199- hemitetartemorion - GRECIA EGINÉTICO\n'
            printf '\n 200- talento - GRECIA ÁTICO \n 201- mina - GRECIA ÁTICO \n 202- decadracma - GRECIA ÁTICO \n 203- tetradracma - GRECIA ÁTICO \n 204- didracma - GRECIA ÁTICO \n 205- estáter - GRECIA ÁTICO \n 206- dracma - GRECIA ÁTICO \n 207- tetróbolo - GRECIA ÁTICO \n 208- trióbolo - GRECIA ÁTICO \n 209- dióbolo - GRECIA ÁTICO \n 210- óbolo - GRECIA ÁTICO \n 211- tritartemorion - GRECIA ÁTICO \n 212- hemióbolo - GRECIA ÁTICO \n 213- trihemitetartemorion - GRECIA ÁTICO \n 214- tetartemorion - GRECIA ÁTICO \n 215- hemitetartemorion - GRECIA ÁTICO\n'
            printf '\n 216- metical - FÉ BAHÁ´I \n 217- nakhud - FÉ BAHÁ´I\n'
            printf '\n 218- talento - BIBLIA \n 219- mina - BIBLIA \n 220- siclo - BIBLIA \n 221- pim - BIBLIA \n 222- beca - BIBLIA \n 223- gera - BIBLIA\n'

            read -r -p $'\n¿A qué unidad quieres convertir los kg? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                1)   printf '%s kT\n' "$(calc "$n1" "n / 1000000")" ;;
                2)   printf '%s T\n' "$(calc "$n1" "n / 1000")" ;;
                3)   printf '%s kg\n' "$(calc "$n1" "n")" ;;
                4)   printf '%s g\n' "$(calc "$n1" "n * 1000")" ;;
                5)   printf '%s cg\n' "$(calc "$n1" "n * 100000")" ;;
                6)   printf '%s mg\n' "$(calc "$n1" "n * 1000000")" ;;
                7)   printf '%s mcg\n' "$(calc "$n1" "n * 1000000000")" ;;
                8)   printf '%s N\n' "$(calc "$n1" "n / 1000 * 9807")" ;;
                9)   printf '%s kN\n' "$(calc "$n1" "n / 1000000 * 9807")" ;;
                10)  printf '%s ct\n' "$(calc "$n1" "n * 5000")" ;;
                11)  printf '%s centner métrico\n' "$(calc "$n1" "n / 100")" ;;
                12)  printf '%s quintal métrico\n' "$(calc "$n1" "n / 100")" ;;
                13)  printf '%s amu\n' "$(calc "$n1" "n * 6.02214129011674e26")" ;;
                14)  printf '%s M\n' "$(calc "$n1" "n * 45945087")" ;;
                15)  printf '%s lb\n' "$(calc "$n1" "n / 1000 * 2679")" ;;
                16)  printf '%s onza\n' "$(calc "$n1" "n / 100 * 3215")" ;;
                17)  printf '%s dracma\n' "$(calc "$n1" "n / 10 * 2572")" ;;
                18)  printf '%s escrúpulo\n' "$(calc "$n1" "n / 10 * 7716")" ;;
                19)  printf '%s grano\n' "$(calc "$n1" "n * 15432")" ;;
                20)  printf '%s lb\n' "$(calc "$n1" "n / 1000 * 2679")" ;;
                21)  printf '%s ozt\n' "$(calc "$n1" "n / 100 * 3215")" ;;
                22)  printf '%s dwt\n' "$(calc "$n1" "n * 643")" ;;
                23)  printf '%s ct\n' "$(calc "$n1" "n * 4878")" ;;
                24)  printf '%s grano\n' "$(calc "$n1" "n * 15432")" ;;
                25)  printf '%s mite\n' "$(calc "$n1" "n * 308647")" ;;
                26)  printf '%s doite\n' "$(calc "$n1" "n * 7407532")" ;;
                27)  printf '%s T larga INGLATERRA\n' "$(calc "$n1" "n / 10000000 * 9842")" ;;
                28)  printf '%s T corta EE. UU.\n' "$(calc "$n1" "n / 1000000 * 1102")" ;;
                29)  printf '%s klb Masa\n' "$(calc "$n1" "n / 1000000 * 2205")" ;;
                30)  printf '%s quintal largo REINO UNIDO\n' "$(calc "$n1" "n / 100000 * 1968")" ;;
                31)  printf '%s centner británico\n' "$(calc "$n1" "n / 100000 * 1968")" ;;
                32)  printf '%s quintal corto EE. UU.\n' "$(calc "$n1" "n / 100000 * 2205")" ;;
                33)  printf '%s st\n' "$(calc "$n1" "n / 10000 * 1575")" ;;
                34)  printf '%s lb\n' "$(calc "$n1" "n / 1000 * 2205")" ;;
                35)  printf '%s oz\n' "$(calc "$n1" "n / 100 * 3527")" ;;
                36)  printf '%s dr\n' "$(calc "$n1" "n / 10 * 5644")" ;;
                37)  printf '%s gr\n' "$(calc "$n1" "n * 15432")" ;;
                38)  printf '%s @\n' "$(calc "$n1" "n / 100000 * 6808")" ;;
                39)  printf '%s T\n' "$(calc "$n1" "n / 100000 * 1261")" ;;
                40)  printf '%s quintal\n' "$(calc "$n1" "n / 100000 * 6808 / 4")" ;;
                41)  printf '%s arrátel\n' "$(calc "$n1" "n / 100000 * 6808 * 32")" ;;
                42)  printf '%s cuarta\n' "$(calc "$n1" "n / 100000 * 6808 * 128")" ;;
                43)  printf '%s onza\n' "$(calc "$n1" "n / 100000 * 6808 * 512")" ;;
                44)  printf '%s octava\n' "$(calc "$n1" "n / 100000 * 6808 * 4096")" ;;
                45)  printf '%s escrópulo\n' "$(calc "$n1" "n / 100000 * 6808 * 12288")" ;;
                46)  printf '%s grano\n' "$(calc "$n1" "n / 100000 * 6808 * 294912")" ;;
                47)  printf '%s T\n' "$(calc "$n1" "n / 1000000 * 3623")" ;;
                48)  printf '%s alqueire de trigo\n' "$(calc "$n1" "n / 100000 * 3212")" ;;
                49)  printf '%s alqueire de centeno\n' "$(calc "$n1" "n / 100000 * 2415")" ;;
                50)  printf '%s alqueire de cebada\n' "$(calc "$n1" "n / 100000 * 3105")" ;;
                51)  printf '%s quintal\n' "$(calc "$n1" "n / 100000 * 3623")" ;;
                52)  printf '%s @\n' "$(calc "$n1" "n / 10000 * 1449")" ;;
                53)  printf '%s £\n' "$(calc "$n1" "n / 1000 * 2174")" ;;
                54)  printf '%s marco\n' "$(calc "$n1" "n / 1000 * 2174 * 2")" ;;
                55)  printf '%s cuarterón\n' "$(calc "$n1" "n / 1000 * 2174 * 4")" ;;
                56)  printf '%s onza\n' "$(calc "$n1" "n / 1000 * 2174 * 16")" ;;
                57)  printf '%s octava\n' "$(calc "$n1" "n / 1000 * 2174 * 128")" ;;
                58)  printf '%s adame\n' "$(calc "$n1" "n / 1000 * 2174 * 256")" ;;
                59)  printf '%s grano\n' "$(calc "$n1" "n / 1000 * 2174 * 9216")" ;;
                60)  printf '%s quintal\n' "$(calc "$n1" "n / 100000 * 2043")" ;;
                61)  printf '%s £\n' "$(calc "$n1" "n / 1000 * 2043")" ;;
                62)  printf '%s berkovets\n' "$(calc "$n1" "n / 1000000 * 6105")" ;;
                63)  printf '%s pud\n' "$(calc "$n1" "n / 1000000 * 6105 * 10")" ;;
                64)  printf '%s £\n' "$(calc "$n1" "n / 1000000 * 6105 * 400")" ;;
                65)  printf '%s lot\n' "$(calc "$n1" "n / 1000000 * 6105 * 12800")" ;;
                66)  printf '%s zolotnik\n' "$(calc "$n1" "n / 1000000 * 6105 * 38400")" ;;
                67)  printf '%s dolya\n' "$(calc "$n1" "n / 1000000 * 6105 * 3686400")" ;;
                68)  printf '%s schiffspfund\n' "$(calc "$n1" "n / 1000000 * 6479")" ;;
                69)  printf '%s doppelzentner\n' "$(calc "$n1" "n / 1000000 * 9719")" ;;
                70)  printf '%s zentner\n' "$(calc "$n1" "n / 100000 * 1944")" ;;
                71)  printf '%s stain\n' "$(calc "$n1" "n / 100000 * 9719")" ;;
                72)  printf '%s pfund\n' "$(calc "$n1" "n / 1000 * 2138")" ;;
                73)  printf '%s mark\n' "$(calc "$n1" "n / 1000 * 2138 * 2")" ;;
                74)  printf '%s unze\n' "$(calc "$n1" "n / 100 * 3421")" ;;
                75)  printf '%s loth\n' "$(calc "$n1" "n / 100 * 3421 * 2")" ;;
                76)  printf '%s quentchen\n' "$(calc "$n1" "n / 10 * 2053")" ;;
                77)  printf '%s quint\n' "$(calc "$n1" "n / 10 * 2737")" ;;
                78)  printf '%s pfennig\n' "$(calc "$n1" "n * 1095")" ;;
                79)  printf '%s gran\n' "$(calc "$n1" "n * 16420")" ;;
                80)  printf '%s kauch\n' "$(calc "$n1" "n / 1000000 * 4464")" ;;
                81)  printf '%s saum\n' "$(calc "$n1" "n / 1000000 * 6493")" ;;
                82)  printf '%s zentner\n' "$(calc "$n1" "n / 100000 * 1786")" ;;
                83)  printf '%s stain\n' "$(calc "$n1" "n / 100000 * 8117")" ;;
                84)  printf '%s pfund\n' "$(calc "$n1" "n / 1000 * 1786")" ;;
                85)  printf '%s mark\n' "$(calc "$n1" "n / 1000 * 1786 * 2")" ;;
                86)  printf '%s vierding\n' "$(calc "$n1" "n / 1000 * 1786 * 4")" ;;
                87)  printf '%s unze\n' "$(calc "$n1" "n / 1000 * 1786 * 16")" ;;
                88)  printf '%s loth\n' "$(calc "$n1" "n / 100 * 6842")" ;;
                89)  printf '%s quentchen\n' "$(calc "$n1" "n / 100 * 6842 * 4")" ;;
                90)  printf '%s denzt\n' "$(calc "$n1" "n / 100 * 6842 * 16")" ;;
                91)  printf '%s skeppspund\n' "$(calc "$n1" "n / 1000000 * 5881")" ;;
                92)  printf '%s lispund\n' "$(calc "$n1" "n / 1000000 * 5881 * 20")" ;;
                93)  printf '%s bismerpund\n' "$(calc "$n1" "n / 1000 * 196")" ;;
                94)  printf '%s skålpund\n' "$(calc "$n1" "n / 1000000 * 5881 * 400")" ;;
                95)  printf '%s mark\n' "$(calc "$n1" "n / 1000000 * 5881 * 800")" ;;
                96)  printf '%s ort\n' "$(calc "$n1" "n / 1000000 * 5881 * 40000")" ;;
                97)  printf '%s jin\n' "$(calc "$n1" "n / 1000 * 1676 * 16")" ;;
                98)  printf '%s liang\n' "$(calc "$n1" "n / 1000 * 1676 * 160")" ;;
                99)  printf '%s qian\n' "$(calc "$n1" "n / 1000 * 1676 * 1600")" ;;
                100) printf '%s fen\n' "$(calc "$n1" "n / 1000 * 1676 * 16000")" ;;
                101) printf '%s li\n' "$(calc "$n1" "n / 1000 * 1676 * 160000")" ;;
                102) printf '%s hao\n' "$(calc "$n1" "n / 1000 * 1676 * 160000")" ;;
                103) printf '%s dan\n' "$(calc "$n1" "n / 100 * 2")" ;;
                104) printf '%s jin\n' "$(calc "$n1" "n * 2")" ;;
                105) printf '%s liang\n' "$(calc "$n1" "n * 32")" ;;
                106) printf '%s qian\n' "$(calc "$n1" "n * 320")" ;;
                107) printf '%s fen\n' "$(calc "$n1" "n * 3200")" ;;
                108) printf '%s li\n' "$(calc "$n1" "n * 32000")" ;;
                109) printf '%s hao\n' "$(calc "$n1" "n * 320000")" ;;
                110) printf '%s si\n' "$(calc "$n1" "n * 3200000")" ;;
                111) printf '%s dan\n' "$(calc "$n1" "n / 100 * 2")" ;;
                112) printf '%s jin\n' "$(calc "$n1" "n * 2")" ;;
                113) printf '%s liang\n' "$(calc "$n1" "n * 20")" ;;
                114) printf '%s qian\n' "$(calc "$n1" "n * 200")" ;;
                115) printf '%s fen\n' "$(calc "$n1" "n * 2000")" ;;
                116) printf '%s li\n' "$(calc "$n1" "n * 20000")" ;;
                117) printf '%s hao\n' "$(calc "$n1" "n * 200000")" ;;
                118) printf '%s si\n' "$(calc "$n1" "n * 2000000")" ;;
                119) printf '%s hu\n' "$(calc "$n1" "n * 20000000")" ;;
                120) printf '%s T corta\n' "$(calc "$n1" "n / 1000000 * 1102")" ;;
                121) printf '%s lb\n' "$(calc "$n1" "n / 1000000 * 1102 * 2000")" ;;
                122) printf '%s oz\n' "$(calc "$n1" "n / 1000000 * 1102 * 32000")" ;;
                123) printf '%s picul\n' "$(calc "$n1" "n / 100000 * 1653")" ;;
                124) printf '%s catty\n' "$(calc "$n1" "n / 1000 * 1653")" ;;
                125) printf '%s tael\n' "$(calc "$n1" "n / 100 * 2646")" ;;
                126) printf '%s mace\n' "$(calc "$n1" "n / 10 * 2646")" ;;
                127) printf '%s candareen\n' "$(calc "$n1" "n * 2646")" ;;
                128) printf '%s tael troy\n' "$(calc "$n1" "n / 100 * 2672")" ;;
                129) printf '%s mace troy\n' "$(calc "$n1" "n / 10 * 2672")" ;;
                130) printf '%s candareen troy\n' "$(calc "$n1" "n * 2672")" ;;
                131) printf '%s kan\n' "$(calc "$n1" "n / 10000 * 2667")" ;;
                132) printf '%s kin\n' "$(calc "$n1" "n / 1000 * 1667")" ;;
                133) printf '%s nyakume\n' "$(calc "$n1" "n / 10000 * 2667 * 10")" ;;
                134) printf '%s monnme\n' "$(calc "$n1" "n / 10000 * 2667 * 1000")" ;;
                135) printf '%s fun\n' "$(calc "$n1" "n / 10000 * 2667 * 10000")" ;;
                136) printf '%s candy\n' "$(calc "$n1" "n / 100000 * 134")" ;;
                137) printf '%s maund\n' "$(calc "$n1" "n / 100000 * 134 * 20")" ;;
                138) printf '%s dhurra\n' "$(calc "$n1" "n / 100000 * 134 * 160")" ;;
                139) printf '%s halk\n' "$(calc "$n1" "n / 100000 * 134 * 640")" ;;
                140) printf '%s sèr\n' "$(calc "$n1" "n / 100000 * 134 * 800")" ;;
                141) printf '%s powa\n' "$(calc "$n1" "n / 100000 * 134 * 3200")" ;;
                142) printf '%s chittak\n' "$(calc "$n1" "n / 100000 * 134 * 12800")" ;;
                143) printf '%s parah\n' "$(calc "$n1" "n / 100000 * 134 * 2400")" ;;
                144) printf '%s tank\n' "$(calc "$n1" "n / 100000 * 134 * 57600")" ;;
                145) printf '%s tolä\n' "$(calc "$n1" "n / 100000 * 134 * 64000")" ;;
                146) printf '%s māshā\n' "$(calc "$n1" "n / 100000 * 134 * 768000")" ;;
                147) printf '%s rattī\n' "$(calc "$n1" "n / 100000 * 134 * 6144000")" ;;
                148) printf '%s hap\n' "$(calc "$n1" "n / 100000 * 1667")" ;;
                149) printf '%s chang\n' "$(calc "$n1" "n / 100000 * 1667 * 50")" ;;
                150) printf '%s tamlueng\n' "$(calc "$n1" "n / 100000 * 1667 * 1000")" ;;
                151) printf '%s baht\n' "$(calc "$n1" "n / 100000 * 1667 * 4000")" ;;
                152) printf '%s baht oro\n' "$(calc "$n1" "n / 100 * 6596")" ;;
                153) printf '%s mayon\n' "$(calc "$n1" "n / 100000 * 1667 * 8000")" ;;
                154) printf '%s salueng\n' "$(calc "$n1" "n / 100000 * 1667 * 16000")" ;;
                155) printf '%s fueang\n' "$(calc "$n1" "n / 100000 * 1667 * 32000")" ;;
                156) printf '%s seek\n' "$(calc "$n1" "n / 100000 * 1667 * 64000")" ;;
                157) printf '%s siao\n' "$(calc "$n1" "n / 100000 * 1667 * 128000")" ;;
                158) printf '%s ath\n' "$(calc "$n1" "n / 100000 * 1667 * 256000")" ;;
                159) printf '%s solos\n' "$(calc "$n1" "n / 100000 * 1667 * 512000")" ;;
                160) printf '%s bia\n' "$(calc "$n1" "n / 100000 * 1667 * 25600000")" ;;
                161) printf '%s £\n' "$(calc "$n1" "n / 100 * 3649 / 12")" ;;
                162) printf '%s onza\n' "$(calc "$n1" "n / 100 * 3649")" ;;
                163) printf '%s semionza\n' "$(calc "$n1" "n / 100 * 3649 * 2")" ;;
                164) printf '%s duella\n' "$(calc "$n1" "n / 100 * 3649 * 3")" ;;
                165) printf '%s sicílico\n' "$(calc "$n1" "n / 100 * 3649 * 4")" ;;
                166) printf '%s sextula\n' "$(calc "$n1" "n / 100 * 3649 * 6")" ;;
                167) printf '%s dracma\n' "$(calc "$n1" "n / 100 * 3649 * 8")" ;;
                168) printf '%s semisextula\n' "$(calc "$n1" "n / 100 * 3649 * 12")" ;;
                169) printf '%s escrúpulo\n' "$(calc "$n1" "n / 100 * 3649 * 24")" ;;
                170) printf '%s óbolo\n' "$(calc "$n1" "n / 100 * 3649 * 48")" ;;
                171) printf '%s síliqua\n' "$(calc "$n1" "n / 100 * 3649 * 144")" ;;
                172) printf '%s deunx\n' "$(calc "$n1" "n / 1000 * 3317")" ;;
                173) printf '%s dextans\n' "$(calc "$n1" "n / 1000 * 3649")" ;;
                174) printf '%s dodrans\n' "$(calc "$n1" "n / 1000 * 4054")" ;;
                175) printf '%s bes\n' "$(calc "$n1" "n / 1000 * 4561")" ;;
                176) printf '%s septunx\n' "$(calc "$n1" "n / 1000 * 5212")" ;;
                177) printf '%s semisse\n' "$(calc "$n1" "n / 100 * 3649 / 6")" ;;
                178) printf '%s quincunx\n' "$(calc "$n1" "n / 1000 * 7297")" ;;
                179) printf '%s triente\n' "$(calc "$n1" "n / 100 * 3649 / 4")" ;;
                180) printf '%s quadrante\n' "$(calc "$n1" "n / 100 * 3649 / 3")" ;;
                181) printf '%s terúncio\n' "$(calc "$n1" "n / 100 * 3649 / 3")" ;;
                182) printf '%s sextante\n' "$(calc "$n1" "n / 100 * 3649 / 2")" ;;
                183) printf '%s sescúncia\n' "$(calc "$n1" "n / 100 * 2432")" ;;
                184) printf '%s talento\n' "$(calc "$n1" "n / 100000 * 2646")" ;;
                185) printf '%s mina\n' "$(calc "$n1" "n / 100000 * 2646 * 60")" ;;
                186) printf '%s decadracma\n' "$(calc "$n1" "n / 100000 * 2646 * 600")" ;;
                187) printf '%s tetradracma\n' "$(calc "$n1" "n / 100000 * 2646 * 1500")" ;;
                188) printf '%s didracma\n' "$(calc "$n1" "n / 100000 * 2646 * 3000")" ;;
                189) printf '%s estáter\n' "$(calc "$n1" "n / 100000 * 2646 * 3000")" ;;
                190) printf '%s dracma\n' "$(calc "$n1" "n / 100000 * 2646 * 6000")" ;;
                191) printf '%s tetróbolo\n' "$(calc "$n1" "n / 100000 * 2646 * 9000")" ;;
                192) printf '%s trióbolo\n' "$(calc "$n1" "n / 100000 * 2646 * 12000")" ;;
                193) printf '%s dióbolo\n' "$(calc "$n1" "n / 100000 * 2646 * 18000")" ;;
                194) printf '%s óbolo\n' "$(calc "$n1" "n / 100000 * 2646 * 36000")" ;;
                195) printf '%s tritartemorion\n' "$(calc "$n1" "n / 100000 * 2646 * 48000")" ;;
                196) printf '%s hemióbolo\n' "$(calc "$n1" "n / 100000 * 2646 * 72000")" ;;
                197) printf '%s trihemitetartemorion\n' "$(calc "$n1" "n / 100000 * 2646 * 24000")" ;;
                198) printf '%s tetartemorion\n' "$(calc "$n1" "n / 100000 * 2646 * 144000")" ;;
                199) printf '%s hemitetartemorion\n' "$(calc "$n1" "n / 100000 * 2646 * 288000")" ;;
                200) printf '%s talento\n' "$(calc "$n1" "n / 100000 * 3858")" ;;
                201) printf '%s mina\n' "$(calc "$n1" "n / 100000 * 3858 * 60")" ;;
                202) printf '%s decadracma\n' "$(calc "$n1" "n / 100000 * 3858 * 600")" ;;
                203) printf '%s tetradracma\n' "$(calc "$n1" "n / 100000 * 3858 * 1500")" ;;
                204) printf '%s didracma\n' "$(calc "$n1" "n / 100000 * 3858 * 3000")" ;;
                205) printf '%s estáter\n' "$(calc "$n1" "n / 100000 * 3858 * 3000")" ;;
                206) printf '%s dracma\n' "$(calc "$n1" "n / 100000 * 3858 * 6000")" ;;
                207) printf '%s tetróbolo\n' "$(calc "$n1" "n / 100000 * 3858 * 9000")" ;;
                208) printf '%s trióbolo\n' "$(calc "$n1" "n / 100000 * 3858 * 12000")" ;;
                209) printf '%s dióbolo\n' "$(calc "$n1" "n / 100000 * 3858 * 18000")" ;;
                210) printf '%s óbolo\n' "$(calc "$n1" "n / 100000 * 3858 * 36000")" ;;
                211) printf '%s tritartemorion\n' "$(calc "$n1" "n / 100000 * 3858 * 48000")" ;;
                212) printf '%s hemióbolo\n' "$(calc "$n1" "n / 100000 * 3858 * 72000")" ;;
                213) printf '%s trihemitetartemorion\n' "$(calc "$n1" "n / 100000 * 3858 * 24000")" ;;
                214) printf '%s tetartemorion\n' "$(calc "$n1" "n / 100000 * 3858 * 144000")" ;;
                215) printf '%s hemitetartemorion\n' "$(calc "$n1" "n / 100000 * 3858 * 288000")" ;;
                216) printf '%s metical\n' "$(calc "$n1" "n / 10 * 2746")" ;;
                217) printf '%s nakhud\n' "$(calc "$n1" "n * 5217")" ;;
                218) printf '%s talento\n' "$(calc "$n1" "n / 100000 * 2939")" ;;
                219) printf '%s mina\n' "$(calc "$n1" "n / 100000 * 2939 * 60")" ;;
                220) printf '%s siclo\n' "$(calc "$n1" "n / 100000 * 2939 * 3000")" ;;
                221) printf '%s pim\n' "$(calc "$n1" "n / 100000 * 2939 * 4500")" ;;
                222) printf '%s beca\n' "$(calc "$n1" "n / 100000 * 2939 * 6000")" ;;
                223) printf '%s gera\n' "$(calc "$n1" "n / 100000 * 2939 * 60000")" ;;
                *)   printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n' ;;
            esac
            printf '¡CATEC le agradece tu consulta!\n'
            ;;

        5)
            read -r -p 'Ingrese un valor en ºC: ' n1
            printf '\nOpciones de conversión:\n'
            printf '\n °F - Fahrenheit - ACTUAL \n K - Kelvin - ACTUAL \n °Re - Réaumur - ACTUAL \n Θ - ACTUAL \n °R - Rankine - HISTORIA \n °N - Newton - HISTORIA \n °Rø - Rømer - HISTORIA \n °De - Delisle - HISTORIA\n'
            read -r -p $'\n¿A qué unidad quieres convertir los ºC? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                "ºC"|"C")   printf '%sºC\n' "$(calc "$n1" "n")" ;;
                "ºF"|"F")   printf '%sºF\n' "$(calc "$n1" "n * 1.8 + 32")" ;;
                "K"|"k")    printf '%sK\n' "$(calc "$n1" "273.15 + n")" ;;
                "ºRe"|"Re") printf '%sºRe\n' "$(calc "$n1" "n * 0.8")" ;;
                "Θ"|"O")    printf '%sΘ\n' "$(calc "$n1" "(273.15 + n) / 1e36 * 7058")" ;;
                "ºR"|"R")   printf '%sºR\n' "$(calc "$n1" "491.7 + n * 1.8")" ;;
                "ºN"|"N")   printf '%sºN\n' "$(calc "$n1" "n * 0.33")" ;;
                "ºRø"|"Ro") printf '%sºRø\n' "$(calc "$n1" "7.5 + n * 0.525")" ;;
                "ºDe"|"De") printf '%sºDe\n' "$(calc "$n1" "150 - n * 1.5")" ;;
                *)          printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n' ;;
            esac
            printf '¡CATEC le agradece tu consulta!\n'
            ;;

        6)
            read -r -p 'Ingrese un valor en km/h: ' n1
            printf '\nOpciones de conversión:\n'
            printf '\n km/s - Kilómetro por segundo - TAMAÑOS MÉTRICOS \n m/s - Metro por segundo - TAMAÑOS MÉTRICOS \n km/min - Kilómetro por minuto - TAMAÑOS MÉTRICOS \n m/min - Metro por minuto - TAMAÑOS MÉTRICOS \n km/h - Kilómetro por hora - TAMAÑOS MÉTRICOS \n m/h - Metro por hora - TAMAÑOS MÉTRICOS \n km/ano - Kilómetro por año - TAMAÑOS MÉTRICOS \n m/ano - Metro por año - TAMAÑOS MÉTRICOS \n mi/s - Milla por segundo - EEUU Y INGLATERRA \n ft/s - Pie por segundo - EEUU Y INGLATERRA \n in/s - Pulgada por segundo - EEUU Y INGLATERRA \n mi/min - Milla por minuto - EEUU Y INGLATERRA \n ft/min - Pie por minuto - EEUU Y INGLATERRA \n in/min - Pulgada por minuto - EEUU Y INGLATERRA \n mph - Milla por hora - EEUU Y INGLATERRA \n ft/h - Pie por hora - EEUU Y INGLATERRA \n in/h - Pulgada por hora - EEUU Y INGLATERRA \n mi/ano - Milla por año - EEUU Y INGLATERRA \n ft/ano - Pie por año - EEUU Y INGLATERRA \n in/ano - Pulgada por año - EEUU Y INGLATERRA \n min/km - Minutos por kilómetro - RITMO \n s/km - Segundos por kilómetro - RITMO \n s/100m - Segundos por 100 metros - RITMO \n min/mi - Minutos por milla - RITMO \n s/mi - Segundos por milla - RITMO \n s/100yds - Segundos por 100 yardas - RITMO \n s/500m - Segundos por 500 metros - RITMO \n nó - Nó (milla náutica por hora) - UNIDADES NÁUTICAS \n mi/h maritima - Milla marítima por hora - UNIDADES NÁUTICAS \n Velocidad del sonido - Velocidad del sonido en el aire - FÍSICA \n Velocidad de la luz - Velocidad de la luz en el vacío - FÍSICA\n'
            read -r -p $'\n¿A qué unidad quieres convertir los km/h? ' opcao
            opcao="${opcao#"${opcao%%[![:space:]]*}"}"
            opcao="${opcao%"${opcao##*[![:space:]]}"}"

            case "$opcao" in
                "km/s")               printf '%s km/s\n' "$(calc "$n1" "n / 10000000 * 2778")" ;;
                "m/s")                printf '%s m/s\n' "$(calc "$n1" "n / 10000 * 2778")" ;;
                "km/min")             printf '%s km/min\n' "$(calc "$n1" "n / 100000 * 1667")" ;;
                "m/min")              printf '%s m/min\n' "$(calc "$n1" "n / 100 * 1667")" ;;
                "km/h")               printf '%s km/h\n' "$(calc "$n1" "n")" ;;
                "m/h")                printf '%s m/h\n' "$(calc "$n1" "n * 1000")" ;;
                "km/año")             printf '%s km/año\n' "$(calc "$n1" "n * 8766")" ;;
                "m/año")              printf '%s m/año\n' "$(calc "$n1" "n * 8765813")" ;;
                "mi/s")               printf '%s mi/s\n' "$(calc "$n1" "n / 10000000 * 1726")" ;;
                "ft/s")               printf '%s ft/s\n' "$(calc "$n1" "n / 10000 * 9113")" ;;
                "in/s")               printf '%s in/s\n' "$(calc "$n1" "n / 100 * 1094")" ;;
                "mi/min")             printf '%s mi/min\n' "$(calc "$n1" "n / 100000 * 1036")" ;;
                "ft/min")             printf '%s ft/min\n' "$(calc "$n1" "n / 100 * 5468")" ;;
                "in/min")             printf '%s in/min\n' "$(calc "$n1" "n / 10 * 6562")" ;;
                "mph")                printf '%s mph\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                "ft/h")               printf '%s ft/h\n' "$(calc "$n1" "n * 3281")" ;;
                "in/h")               printf '%s in/h\n' "$(calc "$n1" "n * 39370")" ;;
                "mi/año")             printf '%s mi/año\n' "$(calc "$n1" "n * 5447")" ;;
                "ft/año")             printf '%s ft/año\n' "$(calc "$n1" "n * 28759228")" ;;
                "in/año")             printf '%s in/año\n' "$(calc "$n1" "n * 345110740")" ;;
                "min/km")             printf '%s min/km\n' "$(calc "$n1" "n * 60 / n / n")" ;;
                "s/km")               printf '%s s/km\n' "$(calc "$n1" "n * 3600 / n / n")" ;;
                "s/100m")             printf '%s s/100m\n' "$(calc "$n1" "n * 360 / n / n")" ;;
                "min/mi")             printf '%s min/mi\n' "$(calc "$n1" "n / 100 * 9656 / n / n")" ;;
                "s/mi")               printf '%s s/mi\n' "$(calc "$n1" "n * 5794 / n / n")" ;;
                "s/100yds")           printf '%s s/100yds\n' "$(calc "$n1" "n / 10 * 3292 / n / n")" ;;
                "s/500m")             printf '%s s/500m\n' "$(calc "$n1" "n * 1800 / n / n")" ;;
                "nó")                 printf '%s nó\n' "$(calc "$n1" "n / 100 * 54")" ;;
                "mi/h maritima")      printf '%s mi/h maritima\n' "$(calc "$n1" "n / 100 * 54")" ;;
                "Velocidad del sonido")  printf '%s Velocidad del sonido en el aire\n' "$(calc "$n1" "n / 1000000 * 817")" ;;
                "Velocidad de la luz")  printf '%s Velocidad de la luz en el vacío\n' "$(calc "$n1" "n / 1000000000000 * 926")" ;;
                *)                    printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n' ;;
            esac
            printf '¡CATEC le agradece tu consulta!\n'
            ;;

        *)
            printf '¡Hemos tenido un problema con los tipos de datos que has introducido!\n'
            ;;
    esac

    printf '¿Quieres realizar otra búsqueda?\n'
    read -r -p $'Escribe [Si] para continuar; de lo contrario, no se llevará a cabo la nueva búsqueda.\n> ' repetir
done

printf '¡CATEC te agradece tu investigación!\n'
