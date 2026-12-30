#!/bin/bash
# Conversor de Unidades em Shell Script
# Autor: Exemplo
# Compatível com bash >= 4

# Mostrar tela de boas-vindas usando whiptail
whiptail --title "Unit Converter - CATEC" --msgbox "Welcome." --fb 10 80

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
    echo "        Unit Converter"
    echo "=============================="
    echo "1) Area"
    echo "2) Capacity"
    echo "3) Length"
    echo "4) Weight"
    echo "5) Temperature"
    echo "6) Speed"
    echo "=============================="
}

repetir="Yes"

while [ "$repetir" = "Yes" ]; do
    mostrar_menu
    read -r -p 'Please enter a number: ' x

    case "$x" in
        1)
            read -r -p 'Enter a value in m²: ' n1
            printf '\nConversion options:\n'
            printf '\n 1- m² - METRIC UNITS \n 2- dm² - METRIC UNITS \n 3- cm² - METRIC UNITS \n 4- mm² - METRIC UNITS \n 5- b - METRIC UNITS \n 6- km² - METRIC UNITS \n 7- hectare - METRIC UNITS \n 8- decare - METRIC UNITS \n 9- a - METRIC UNITS\n'
            printf '\n 10- township - USA AND ENGLAND \n 11- square mile - USA AND ENGLAND \n 12- homestead - USA AND ENGLAND \n 13- acre - USA AND ENGLAND \n 14- rood - USA AND ENGLAND \n 15- square rod - USA AND ENGLAND \n 16- perch - USA AND ENGLAND \n 17- yd² - USA AND ENGLAND \n 18- ft² - USA AND ENGLAND \n 19- in² - USA AND ENGLAND \n 20- th² - USA AND ENGLAND\n'
            printf '\n 21- shaku - JAPAN \n 22- go - JAPAN \n 23- jo - JAPAN \n 24- tsubo - JAPAN \n 25- bu - JAPAN \n 26- se - JAPAN \n 27- tan - JAPAN \n 28- cho - JAPAN\n'
            printf '\n 29- qing - CHINA 1915#1930 \n 30- mu - CHINA 1915#1930 \n 31- fen - CHINA 1915#1930 \n 32- fang zhang - CHINA 1915#1930 \n 33- li - CHINA 1915#1930 \n 34- hao - CHINA 1915#1930 \n 35- fang chi - CHINA 1915#1930 \n 36- fang cun - CHINA 1915#1930\n'
            printf '\n 37- qing - CHINA 1930#TODAY \n 38- mu - CHINA 1930#TODAY \n 39- fen - CHINA 1930#TODAY \n 40- fang zhang - CHINA 1930#TODAY \n 41- li - CHINA 1930#TODAY \n 42- hao - CHINA 1930#TODAY \n 43- fang chi - CHINA 1930#TODAY \n 44- fang cun - CHINA 1930#TODAY\n'
            printf '\n 45- rai - THAILAND \n 46- ngan - THAILAND \n 47- tarang wah - THAILAND\n'
            printf '\n 48- plethron - GREECE \n 49- aroura - GREECE \n 50- hektos - GREECE \n 51- hēmiektos - GREECE \n 52- dodecaorgion - GREECE \n 53- decaorgion - GREECE \n 54- akaina - GREECE \n 55- hexapodēs or orgya - GREECE \n 56- bema or diploum - GREECE \n 57- pous - GREECE\n'
            printf '\n 58- saltus - ROME \n 59- centurium - ROME \n 60- geredium - ROME \n 61- uger - ROME \n 62- akt square - ROME \n 63- klima - ROME \n 64- akt small square - ROME \n 65- decimpeda square - ROME \n 66- ped commom square - ROME \n 67- ped legal square - ROME\n'
            printf '\n 68- arpent - ANCIENT FRANCE \n 69- perche - ANCIENT FRANCE \n 70- toise square - ANCIENT FRANCE \n 71- pied - ANCIENT FRANCE \n 72- pouce - ANCIENT FRANCE\n'
            printf '\n 73- legua - ANCIENT SPAIN \n 74- labor - ANCIENT SPAIN \n 75- caballería - ANCIENT SPAIN \n 76- yugada - ANCIENT SPAIN \n 77- fanegada - ANCIENT SPAIN \n 78- aranzada - ANCIENT SPAIN \n 79- cuerda de Puerto Rico - ANCIENT SPAIN \n 80- celemin - ANCIENT SPAIN \n 81- cuartillo - ANCIENT SPAIN \n 82- estadal square - ANCIENT SPAIN \n 83- vara square - ANCIENT SPAIN \n 84- pie square - ANCIENT SPAIN\n'
            printf '\n 85- braça quadrada - ANCIENT PORTUGAL \n 86- vara quadrada - ANCIENT PORTUGAL \n 87- palmo quadrado - ANCIENT PORTUGAL \n 88- polegada quadrada - ANCIENT PORTUGAL\n'
            printf '\n 89- desyatina country - ANCIENT RUSSIA \n 90- desyatina farmers - ANCIENT RUSSIA \n 91- verst country - ANCIENT RUSSIA \n 92- arshin country - ANCIENT RUSSIA \n 93- foot square - ANCIENT RUSSIA\n'
            printf '\n 94- dulum (дулум) from Bosnia, Herzegovina, and Serbia - NOWADAYS \n 95- dynym or dylym from Albania - NOWADAYS \n 96- donum from Cyprus - NOWADAYS \n 97- skales (σκάλες) from Cyprus - NOWADAYS \n 98- Greek stremma - NOWADAYS \n 99- Turkish stremma from Greek - NOWADAYS \n 100- dunam of Iraq - NOWADAYS \n 101- dunam (dönüm, دونم) from Turkey, Syria, Israel, Palestine, Jordan, Lebanon - NOWADAYS \n 102- dunam (dönüm, دونم) ancient (before 1928) from Turkey, Syria, Israel, Palestine, Jordan, Lebanon - NOWADAYS \n 103- feddan (فدّان) from Egypt, Sudan, Syria, Oman - NOWADAYS \n 104- kirat (قيراط) from Egypt - NOWADAYS \n 105- manzana from Argentina - NOWADAYS \n 106- manzana from Belize - NOWADAYS \n 107- manzana from Costa Rica - NOWADAYS \n 108- manzana from Guatemala - NOWADAYS \n 109- manzana from Honduras - NOWADAYS \n 110- manzana from Nicaragua - NOWADAYS \n 111- cuadra from Argentina - NOWADAYS \n 112- cuadra from Chile - NOWADAYS \n 113- cuadra from Ecuador - NOWADAYS \n 114- cuadra from Paraguay - NOWADAYS \n 115- cuadra from Peru - NOWADAYS \n 116- cuadra from Uruguay - NOWADAYS \n 117- square rod from Panama and Colombia - NOWADAYS \n 118- square rod from Chile, Costa Rica, Dominican Republic, Ecuador, El Salvador, Guatemala, Honduras, Mexico, Nicaragua, Peru, Sao Tome and Principe, and Venezuela - NOWADAYS \n 119- Cuban square rod - NOWADAYS \n 120- Argentine, Paraguayan, and Uruguayan square rod - NOWADAYS \n 121- Brazilian square rod - NOWADAYS\n'
            printf '\n 122- circular inch - GAUGE OF WIRES \n 123- kcmil, MCM - GAUGE OF WIRES \n 124- cmil - GAUGE OF WIRES\n'
            printf '\n 125- L² - NATURALS\n'

            read -r -p $'\nYou want to convert m² to which unit? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                1)   printf '%s m²\n' "$(calc "$n1" "n")" ;;
                2)   printf '%s dm²\n' "$(calc "$n1" "n * 100")" ;;
                3)   printf '%s cm²\n' "$(calc "$n1" "n * 10000")" ;;
                4)   printf '%s mm²\n' "$(calc "$n1" "n * 1000000")" ;;
                5)   printf '%s b\n' "$(calc "$n1" "n * 1e28")" ;;
                6)   printf '%s km²\n' "$(calc "$n1" "n / 1000000")" ;;
                7)   printf '%s hectare\n' "$(calc "$n1" "n / 10000")" ;;
                8)   printf '%s decare\n' "$(calc "$n1" "n / 1000")" ;;
                9)   printf '%s a\n' "$(calc "$n1" "n / 100")" ;;
                10)  printf '%s township\n' "$(calc "$n1" "n * 1073 / 100000000000")" ;;
                11)  printf '%s square mile\n' "$(calc "$n1" "n * 3861 / 10000000000")" ;;
                12)  printf '%s homestead\n' "$(calc "$n1" "n * 1544 / 1000000000")" ;;
                13)  printf '%s acre\n' "$(calc "$n1" "n * 2471 / 10000000")" ;;
                14)  printf '%s rood\n' "$(calc "$n1" "n * 9884 / 10000000")" ;;
                15)  printf '%s square rod\n' "$(calc "$n1" "n * 3954 / 100000")" ;;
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
                55)  printf '%s hexapodēs or orgya\n' "$(calc "$n1" "n * 2924 / 10000")" ;;
                56)  printf '%s bema or diploum\n' "$(calc "$n1" "n * 4211 / 10000")" ;;
                57)  printf '%s pous\n' "$(calc "$n1" "n * 1053 / 100")" ;;
                58)  printf '%s saltus\n' "$(calc "$n1" "n * 4249 / 10000000000")" ;;
                59)  printf '%s centurium\n' "$(calc "$n1" "n * 17 / 10000000")" ;;
                60)  printf '%s geredium\n' "$(calc "$n1" "n * 17 / 100000")" ;;
                61)  printf '%s uger\n' "$(calc "$n1" "n * 3399 / 10000000")" ;;
                62)  printf '%s akt square\n' "$(calc "$n1" "n * 6799 / 10000000")" ;;
                63)  printf '%s klima\n' "$(calc "$n1" "n * 272 / 100000")" ;;
                64)  printf '%s akt small square\n' "$(calc "$n1" "n * 2448 / 100000")" ;;
                65)  printf '%s decimpeda square\n' "$(calc "$n1" "n * 979 / 10000")" ;;
                66)  printf '%s ped commom square\n' "$(calc "$n1" "n * 979 / 100")" ;;
                67)  printf '%s ped legal square\n' "$(calc "$n1" "n * 114 / 10")" ;;
                68)  printf '%s arpent\n' "$(calc "$n1" "n * 2925 / 10000000")" ;;
                69)  printf '%s perche\n' "$(calc "$n1" "n * 2925 / 100000")" ;;
                70)  printf '%s toise square\n' "$(calc "$n1" "n * 2632 / 10000")" ;;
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
                82)  printf '%s estadal square\n' "$(calc "$n1" "n * 8945 / 100000")" ;;
                83)  printf '%s vara square\n' "$(calc "$n1" "n * 1431 / 1000")" ;;
                84)  printf '%s pie square\n' "$(calc "$n1" "n * 1288 / 100")" ;;
                85)  printf '%s braça quadrada\n' "$(calc "$n1" "n * 2066 / 10000")" ;;
                86)  printf '%s vara quadrada\n' "$(calc "$n1" "n * 8264 / 10000")" ;;
                87)  printf '%s palmo quadrado\n' "$(calc "$n1" "n * 2066 / 100")" ;;
                88)  printf '%s polegada quadrada\n' "$(calc "$n1" "n * 1322")" ;;
                89)  printf '%s desyatina country\n' "$(calc "$n1" "n * 9153 / 100000000")" ;;
                90)  printf '%s desyatina farmers\n' "$(calc "$n1" "n * 6865 / 100000000")" ;;
                91)  printf '%s verst square\n' "$(calc "$n1" "n * 8787 / 10000000000")" ;;
                92)  printf '%s arshin square\n' "$(calc "$n1" "n * 1977 / 1000")" ;;
                93)  printf '%s foot square\n' "$(calc "$n1" "n * 1176 / 100")" ;;
                94)  printf '%s dulum\n' "$(calc "$n1" "n / 1000")" ;;
                95)  printf '%s dynym ou dylym\n' "$(calc "$n1" "n / 1000")" ;;
                96)  printf '%s donum\n' "$(calc "$n1" "n * 2446 / 1000000")" ;;
                97)  printf '%s skales\n' "$(calc "$n1" "n / 1000")" ;;
                98)  printf '%s stremma of Greece\n' "$(calc "$n1" "n / 1000")" ;;
                99)  printf '%s stremma of Turkey\n' "$(calc "$n1" "n * 7874 / 10000000")" ;;
                100) printf '%s dunam of Iraq\n' "$(calc "$n1" "n * 4 / 10000")" ;;
                101) printf '%s dönüm\n' "$(calc "$n1" "n / 1000")" ;;
                102) printf '%s dönüm antigo\n' "$(calc "$n1" "n * 1088 / 1000000")" ;;
                103) printf '%s feddan\n' "$(calc "$n1" "n * 2381 / 10000000")" ;;
                104) printf '%s kirat\n' "$(calc "$n1" "n * 5714 / 1000000")" ;;
                105) printf '%s manzana from Argentina\n' "$(calc "$n1" "n / 10000")" ;;
                106) printf '%s manzana from Belize\n' "$(calc "$n1" "n * 1197 / 10000000")" ;;
                107) printf '%s manzana from Costa Rica\n' "$(calc "$n1" "n * 1431 / 10000000")" ;;
                108) printf '%s manzana from Guatemala\n' "$(calc "$n1" "n * 1417 / 10000000")" ;;
                109) printf '%s manzana from Honduras\n' "$(calc "$n1" "n * 1434 / 10000000")" ;;
                110) printf '%s manzana from Nicaragua\n' "$(calc "$n1" "n * 1429 / 10000000")" ;;
                111) printf '%s cuadra from Argentina\n' "$(calc "$n1" "n * 5928 / 100000000")" ;;
                112) printf '%s cuadra from Chile\n' "$(calc "$n1" "n * 6359 / 100000000")" ;;
                113) printf '%s cuadra from Ecuador\n' "$(calc "$n1" "n * 1417 / 10000000")" ;;
                114) printf '%s cuadra from Paraguay\n' "$(calc "$n1" "n * 1333 / 10000000")" ;;
                115) printf '%s cuadra from Peru\n' "$(calc "$n1" "n / 10000")" ;;
                116) printf '%s cuadra from Uruguay\n' "$(calc "$n1" "n * 1355 / 10000000")" ;;
                117) printf '%s square rod from Panama and Colombia\n' "$(calc "$n1" "n * 1563 / 1000")" ;;
                118) printf '%s square rod from Chile, Costa Rica, Dominican Republic, Ecuador, El Salvador, Guatemala, Honduras, Mexico, Nicaragua, Peru, Sao Tome and Principe, and Venezuela\n' "$(calc "$n1" "n * 1417 / 1000")" ;;
                119) printf '%s Cuban square rod\n' "$(calc "$n1" "n * 1391 / 1000")" ;;
                120) printf '%s Argentine, Paraguayan, and Uruguayan square rod\n' "$(calc "$n1" "n * 1336 / 1000")" ;;
                121) printf '%s Brazilian square rod\n' "$(calc "$n1" "n * 8264 / 10000")" ;;
                122) printf '%s circular inch\n' "$(calc "$n1" "n * 1974")" ;;
                123) printf '%s kcmil, MCM\n' "$(calc "$n1" "n * 1973525")" ;;
                124) printf '%s cmil\n' "$(calc "$n1" "n * 1973525241")" ;;
                125) printf '%s L²\n' "$(calc "$n1" "n / 1e72 * 3828")" ;;
                *)   printf 'We had a problem with the data types you entered!\n' ;;
            esac
            printf 'The CATEC thanks you for your inquiry!\n'
            ;;

        2)
            read -r -p 'Enter a value in l: ' n1
            printf '\nConversion options:\n'
            printf '\n 1- hl - METRIC MEASURES \n 2- decalitro - METRIC MEASURES \n 3- l - METRIC MEASURES \n 4- dl - METRIC MEASURES \n 5- cl - METRIC MEASURES \n 6- ml - METRIC MEASURES \n 7- µl - METRIC MEASURES \n 8- km³ - METRIC MEASURES \n 9- m³ - METRIC MEASURES \n 10- dm³ - METRIC MEASURES \n 11- cc - METRIC MEASURES \n 12- mm³ - METRIC MEASURES \n 13- acre-foot - USA LIQUIDS \n 14- barrel (oil) - USA LIQUIDS \n 15- gal - USA LIQUIDS \n 16- qt - USA LIQUIDS \n 17- pt - USA LIQUIDS \n 18- gill - USA LIQUIDS \n 19- fl oz - USA LIQUIDS \n 20- fl dr - USA LIQUIDS \n 21- min - USA LIQUIDS \n 22- barrel - USA LIQUIDS \n 23- bu - USA LIQUIDS \n 24- pk - USA LIQUIDS \n 25- gal - USA LIQUIDS \n 26- qt - USA LIQUIDS \n 27- pt - USA LIQUIDS \n 28- pt - APOTHECARIES \n 29- glass cup - APOTHECARIES \n 30- morning cup - APOTHECARIES \n 31- tea cup - APOTHECARIES \n 32- wine glass - APOTHECARIES \n 33- ƒ℥ - APOTHECARIES \n 34- tablespoon - APOTHECARIES \n 35- dessert spoon - APOTHECARIES \n 36- ƒʒ - APOTHECARIES \n 37- teaspoon - APOTHECARIES \n 38- minim - APOTHECARIES \n 39- perch - ENGLAND \n 40- barrel - ENGLAND \n 41- bu - ENGLAND \n 42- pk - ENGLAND \n 43- gal - ENGLAND \n 44- qt - ENGLAND \n 45- pt - ENGLAND \n 46- oz - ENGLAND \n 47- fl dr - ENGLAND \n 48- liquid scrupule - ENGLAND \n 49- min - ENGLAND\n'
            printf '\n 50- mi³ - USA/ENGLAND \n 51- mcf - USA/ENGLAND \n 52- yd³ - USA/ENGLAND \n 53- ccf - USA/ENGLAND \n 54- ft³ - USA/ENGLAND \n 55- in³ - USA/ENGLAND\n'
            printf '\n 56- tun - ENGLAND|WINE \n 57- butt - ENGLAND|WINE \n 58- puncheon - ENGLAND|WINE \n 59- hogsheads - ENGLAND|WINE \n 60- tierce - ENGLAND|WINE \n 61- barrel - ENGLAND|WINE \n 62- rundlet - ENGLAND|WINE\n'
            printf '\n 63- hogsheads - ENGLAND|BEER \n 64- barrel - ENGLAND|BEER \n 65- kilderkin - ENGLAND|BEER \n 66- firkin - ENGLAND|BEER \n 67- pin - ENGLAND|BEER\n'
            printf '\n 68- Barrel of American beer - USA|BEER \n 69- Half-barrel of American beer - USA|BEER \n 70- Keg of American beer (typical) - USA|BEER \n 71- Quarter-barrel of American beer - USA|BEER\n'
            printf '\n 72- cup - USA~KITCHEN \n 73- soup spoon - USA~KITCHEN \n 74- tea spoon - USA~KITCHEN\n'
            printf '\n 75- soup spoon - AUSTRALIA~KITCHEN \n 76- dessert spoon - AUSTRALIA~KITCHEN \n 77- tea spoon - AUSTRALIA~KITCHEN\n'
            printf '\n 78- cup - KITCHEN \n 79- soup spoon - KITCHEN \n 80- tea spoon - KITCHEN\n'
            printf '\n 81- L³ - NATURAL UNITS\n'
            printf '\n 82- pc³ - ASTRONOMY \n 83- lightyear cubic - ASTRONOMY \n 84- minute-light cubic - ASTRONOMY \n 85- second-light cubic - ASTRONOMY\n'
            printf '\n 86- Displacement - NAVAL \n 87- Register ton - NAVAL \n 88- Panama Channel Universal Measurement System - NAVAL\n'
            printf '\n 89- million of board-feet (mmfbm, mmbdft, mmbf) - WOOD \n 90- rope - WOOD \n 91- thousand board-feet (mfbm, mbdft, mbf) - WOOD \n 92- HT - WOOD \n 93- ton cubic of wood - WOOD \n 94- stere - WOOD \n 95- hoppus foot, hoppus ft³ (h ft) - WOOD \n 96- board-foot (fbmm, bdft, bf) - WOOD\n'
            printf '\n 97- sai - JAPAN \n 98- shaku - JAPAN \n 99- go - JAPAN \n 100- sho - JAPAN \n 101- to - JAPAN \n 102- koku - JAPAN\n'
            printf '\n 103- dan - CHINA 1915#1930 \n 104- hu - CHINA 1915#1930 \n 105- dou - CHINA 1915#1930 \n 106- sheng - CHINA 1915#1930 \n 107- ge - CHINA 1915#1930 \n 108- shao - CHINA 1915#1930\n'
            printf '\n 109- dan - CHINA 1930#TODAY \n 110- dou - CHINA 1930#TODAY \n 111- sheng - CHINA 1930#TODAY \n 112- ge - CHINA 1930#TODAY \n 113- shao - CHINA 1930#TODAY \n 114- cuo - CHINA 1930#TODAY\n'
            printf '\n 115- kwian - THAILAND \n 116- sat - THAILAND \n 117- thang - THAILAND \n 118- thanan - THAILAND \n 119- fai mue - THAILAND \n 120- kam mue - THAILAND \n 121- yip mue - THAILAND\n'
            printf '\n 122- medimnos - GREECE ARTIC DRIED \n 123- hekteus - GREECE ARTIC DRIED \n 124- hēmiekton - GREECE ARTIC DRIED \n 125- choinix - GREECE ARTIC DRIED \n 126- xestēs - GREECE ARTIC DRIED \n 127- kotylē or hēmina - GREECE ARTIC DRIED \n 128- oxybathon - GREECE ARTIC DRIED \n 129- kyathos - GREECE ARTIC DRIED \n 130- kochliarion - GREECE ARTIC DRIED\n'
            printf '\n 131- metrētēs - GREECE ARTIC LIQUID \n 132- keramion - GREECE ARTIC LIQUID \n 133- chous - GREECE ARTIC LIQUID \n 134- xestēs - GREECE ARTIC LIQUID \n 135- kotylē, tryblion or hēmina - GREECE ARTIC LIQUID \n 136- tetarton, hēmikotylē - GREECE ARTIC LIQUID \n 137- oxybathon - GREECE ARTIC LIQUID \n 138- kyathos - GREECE ARTIC LIQUID \n 139- konchē - GREECE ARTIC LIQUID \n 140- mystron - GREECE ARTIC LIQUID \n 141- chēmē - GREECE ARTIC LIQUID \n 142- kochliarion - GREECE ARTIC LIQUID\n'
            printf '\n 143- culeus - ROME \n 144- amphora quadrantal - ROME \n 145- urna - ROME \n 146- modius castrensis - ROME \n 147- modius - ROME \n 148- semimodius - ROME \n 149- congius - ROME \n 150- sextarius - ROME \n 151- hemina - ROME \n 152- cotyla - ROME \n 153- triens - ROME \n 154- quartarius - ROME \n 155- sextans - ROME \n 156- acetabulum - ROME \n 157- cyathus - ROME \n 158- ligula - ROME\n'
            printf '\n 159- cahíz - ANCIENT SPAIN DRIED \n 160- fanega - ANCIENT SPAIN DRIED \n 161- cuartilla - ANCIENT SPAIN DRIED \n 162- celemín - ANCIENT SPAIN DRIED \n 163- medio - ANCIENT SPAIN DRIED \n 164- cuartillo - ANCIENT SPAIN DRIED \n 165- ochavo - ANCIENT SPAIN DRIED\n'
            printf '\n 166- moyo - ANCIENT SPAIN LIQUID \n 167- cántara - ANCIENT SPAIN LIQUID \n 168- arroba - ANCIENT SPAIN LIQUID \n 169- azumbre - ANCIENT SPAIN LIQUID \n 170- botella - ANCIENT SPAIN LIQUID \n 171- cuartillo - ANCIENT SPAIN LIQUID \n 172- copa - ANCIENT SPAIN LIQUID \n 173- panilla - ANCIENT SPAIN LIQUID \n 174- cortadillo - ANCIENT SPAIN LIQUID\n'
            printf '\n 175- moio - ANCIENT PORTUGAL DRIED \n 176- fanga - ANCIENT PORTUGAL DRIED \n 177- alqueire - ANCIENT PORTUGAL DRIED \n 178- quarta - ANCIENT PORTUGAL DRIED \n 179- oitava - ANCIENT PORTUGAL DRIED \n 180- maquia - ANCIENT PORTUGAL DRIED \n 181- selamim - ANCIENT PORTUGAL DRIED \n 182- meio-selamim - ANCIENT PORTUGAL DRIED \n 183- quarto de selamim - ANCIENT PORTUGAL DRIED\n'
            printf '\n 184- tonel - ANCIENT PORTUGAL LIQUID \n 185- pipa - ANCIENT PORTUGAL LIQUID \n 186- almude - ANCIENT PORTUGAL LIQUID \n 187- cântaro - ANCIENT PORTUGAL LIQUID \n 188- pote - ANCIENT PORTUGAL LIQUID \n 189- canada - ANCIENT PORTUGAL LIQUID \n 190- quartilho - ANCIENT PORTUGAL LIQUID \n 191- meio-quartilho - ANCIENT PORTUGAL LIQUID \n 192- quarto de quartilho - ANCIENT PORTUGAL LIQUID\n'
            printf '\n 193- minot - ANCIENT FRANCE \n 194- litron - ANCIENT FRANCE\n'
            printf '\n 195- cetverik - ANCIENT RUSSIA DRIED \n 196- vedro - ANCIENT RUSSIA DRIED \n 197- garnetz - ANCIENT RUSSIA DRIED\n'
            printf '\n 198- vedro - ANCIENT RUSSIA LIQUID \n 199- shtoff - ANCIENT RUSSIA LIQUID \n 200- chetvert - ANCIENT RUSSIA LIQUID \n 201- bottle of wine - ANCIENT RUSSIA LIQUID \n 202- bottle of vodka - ANCIENT RUSSIA LIQUID \n 203- charka - ANCIENT RUSSIA LIQUID \n 204- shkalik - ANCIENT RUSSIA LIQUID\n'
            printf '\n 205- coro - BIBLE DRIED \n 206- letec - BIBLE DRIED \n 207- efa - BIBLE DRIED \n 208- seá - BIBLE DRIED \n 209- cabe - BIBLE DRIED \n 210- log - BIBLE DRIED \n 211- bezah - BIBLE DRIED \n 212- kezayit - BIBLE DRIED\n'
            printf '\n 213- bato - BIBLE LIQUID \n 214- hin - BIBLE LIQUID \n 215- log - BIBLE LIQUID\n'

            read -r -p $'\nYou want to convert l to which unit? ' opcao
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
                13)  printf '%s acre-foot\n' "$(calc "$n1" "n / 10000000000 * 8107")" ;;
                14)  printf '%s barrel (oil)\n' "$(calc "$n1" "n / 100000 * 629")" ;;
                15)  printf '%s gal\n' "$(calc "$n1" "n / 10000 * 2642")" ;;
                16)  printf '%s qt\n' "$(calc "$n1" "n / 1000 * 1057")" ;;
                17)  printf '%s pt\n' "$(calc "$n1" "n / 1000 * 2113")" ;;
                18)  printf '%s gill\n' "$(calc "$n1" "n / 1000 * 8454")" ;;
                19)  printf '%s fl oz\n' "$(calc "$n1" "n / 100 * 3381")" ;;
                20)  printf '%s fl dr\n' "$(calc "$n1" "n / 10 * 2705")" ;;
                21)  printf '%s min\n' "$(calc "$n1" "n * 16231")" ;;
                22)  printf '%s barrel\n' "$(calc "$n1" "n / 1000000 * 8648")" ;;
                23)  printf '%s bu\n' "$(calc "$n1" "n / 100000 * 2838")" ;;
                24)  printf '%s pk\n' "$(calc "$n1" "n / 10000 * 1135")" ;;
                25)  printf '%s gal\n' "$(calc "$n1" "n / 1000 * 227")" ;;
                26)  printf '%s qt\n' "$(calc "$n1" "n / 10000 * 9081")" ;;
                27)  printf '%s pt\n' "$(calc "$n1" "n / 1000 * 1816")" ;;
                28)  printf '%s pt\n' "$(calc "$n1" "n / 1000 * 2113")" ;;
                29)  printf '%s glass cup\n' "$(calc "$n1" "n / 1000 * 4227")" ;;
                30)  printf '%s morning cup\n' "$(calc "$n1" "n / 1000 * 4227")" ;;
                31)  printf '%s tea cup\n' "$(calc "$n1" "n / 1000 * 6763")" ;;
                32)  printf '%s wine glass\n' "$(calc "$n1" "n / 100 * 1691")" ;;
                33)  printf '%s ƒ℥\n' "$(calc "$n1" "n / 100 * 3381")" ;;
                34)  printf '%s soup spoon\n' "$(calc "$n1" "n / 100 * 6763")" ;;
                35)  printf '%s dessert spoon\n' "$(calc "$n1" "n / 10 * 1353")" ;;
                36)  printf '%s ƒʒ\n' "$(calc "$n1" "n / 10 * 2705")" ;;
                37)  printf '%s tea spoon\n' "$(calc "$n1" "n / 10 * 2705")" ;;
                38)  printf '%s minim\n' "$(calc "$n1" "n * 16231")" ;;
                39)  printf '%s perch\n' "$(calc "$n1" "n / 1000000 * 1427")" ;;
                40)  printf '%s barrel\n' "$(calc "$n1" "n / 100000 * 611")" ;;
                41)  printf '%s bu\n' "$(calc "$n1" "n / 10000 * 275")" ;;
                42)  printf '%s pk\n' "$(calc "$n1" "n / 100 * 11")" ;;
                43)  printf '%s gal\n' "$(calc "$n1" "n / 100 * 22")" ;;
                44)  printf '%s qt\n' "$(calc "$n1" "n / 10000 * 8799")" ;;
                45)  printf '%s pt\n' "$(calc "$n1" "n / 100 * 176")" ;;
                46)  printf '%s oz\n' "$(calc "$n1" "n / 10 * 352")" ;;
                47)  printf '%s fl dr\n' "$(calc "$n1" "n / 10 * 2816")" ;;
                48)  printf '%s liquid scrupule\n' "$(calc "$n1" "n / 10 * 8447")" ;;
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
                61)  printf '%s barrel\n' "$(calc "$n1" "n / 100000 * 838")" ;;
                62)  printf '%s rundlet\n' "$(calc "$n1" "n / 100000 * 1466")" ;;
                63)  printf '%s hogsheads\n' "$(calc "$n1" "n / 1000000 * 1018")" ;;
                64)  printf '%s barrel\n' "$(calc "$n1" "n / 100000 * 611")" ;;
                65)  printf '%s kilderkin\n' "$(calc "$n1" "n / 100000 * 1222")" ;;
                66)  printf '%s firkin\n' "$(calc "$n1" "n / 100000 * 1222 * 2")" ;;
                67)  printf '%s pin\n' "$(calc "$n1" "n / 100000 * 1222 * 4")" ;;
                68)  printf '%s Barrel of American beer\n' "$(calc "$n1" "n / 1000000 * 8522")" ;;
                69)  printf '%s Half-barrel of American beer\n' "$(calc "$n1" "n / 100000 * 1704")" ;;
                70)  printf '%s Keg of American beer (typical)\n' "$(calc "$n1" "n / 100000 * 1704")" ;;
                71)  printf '%s Quarter barrel of American beer\n' "$(calc "$n1" "n / 100000 * 3409")" ;;
                72)  printf '%s cup\n' "$(calc "$n1" "n / 1000 * 4227")" ;;
                73)  printf '%s soup spoon\n' "$(calc "$n1" "n / 100 * 6763")" ;;
                74)  printf '%s tea spoon\n' "$(calc "$n1" "n / 10 * 2029")" ;;
                75)  printf '%s soup spoon\n' "$(calc "$n1" "n * 50")" ;;
                76)  printf '%s dessert spoon\n' "$(calc "$n1" "n * 100")" ;;
                77)  printf '%s tea spoon\n' "$(calc "$n1" "n * 200")" ;;
                78)  printf '%s cup\n' "$(calc "$n1" "n / 1000 * 4167")" ;;
                79)  printf '%s soup spoon\n' "$(calc "$n1" "n / 100 * 6667")" ;;
                80)  printf '%s tea spoon\n' "$(calc "$n1" "n * 200")" ;;
                81)  printf '%s L³\n' "$(calc "$n1" "n * 2.3673177579607e101")" ;;
                82)  printf '%s pc³\n' "$(calc "$n1" "n / 1e56 * 3404")" ;;
                83)  printf '%s lightyear cubic\n' "$(calc "$n1" "n / 1e54 * 1181")" ;;
                84)  printf '%s minute-light cubic\n' "$(calc "$n1" "n / 1e37 * 1718")" ;;
                85)  printf '%s second-light cubic\n' "$(calc "$n1" "n / 1e32 * 3711")" ;;
                86)  printf '%s Displacement\n' "$(calc "$n1" "n / 100000 * 14")" ;;
                87)  printf '%s Register ton\n' "$(calc "$n1" "n / 10000000 * 3531")" ;;
                88)  printf '%s Panama Channel Universal Measurement System\n' "$(calc "$n1" "n / 10000000 * 3531")" ;;
                89)  printf '%s million of board-feet (mmfbm, mmbdft, mmbf)\n' "$(calc "$n1" "n / 10000000000 * 4238")" ;;
                90)  printf '%s rope\n' "$(calc "$n1" "n / 10000000 * 2759")" ;;
                91)  printf '%s thousand board-feet (mfbm, mbdft, mbf)\n' "$(calc "$n1" "n / 10000000 * 4238")" ;;
                92)  printf '%s HT\n' "$(calc "$n1" "n / 10000000 * 5547")" ;;
                93)  printf '%s ton cubic of wood\n' "$(calc "$n1" "n / 10000000 * 8829")" ;;
                94)  printf '%s stere\n' "$(calc "$n1" "n / 1000 * 1")" ;;
                95)  printf '%s hoppus foot, hoppus ft³ (h ft)\n' "$(calc "$n1" "n / 100000 * 2774")" ;;
                96)  printf '%s board-foot (fbmm, bdft, bf)\n' "$(calc "$n1" "n / 10000 * 4238")" ;;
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
                127) printf '%s kotylē or hēmina\n' "$(calc "$n1" "n / 1000 * 3757")" ;;
                128) printf '%s oxybathon\n' "$(calc "$n1" "n / 100 * 1503")" ;;
                129) printf '%s kyathos\n' "$(calc "$n1" "n / 100 * 2254")" ;;
                130) printf '%s kochliarion\n' "$(calc "$n1" "n / 10 * 2254")" ;;
                131) printf '%s metrētēs\n' "$(calc "$n1" "n / 100000 * 2609")" ;;
                132) printf '%s keramion\n' "$(calc "$n1" "n / 100000 * 3914")" ;;
                133) printf '%s chous\n' "$(calc "$n1" "n / 10000 * 3131")" ;;
                134) printf '%s xestēs\n' "$(calc "$n1" "n / 1000 * 1879")" ;;
                135) printf '%s kotylē, tryblion or hēmina\n' "$(calc "$n1" "n / 1000 * 3757")" ;;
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
                201) printf '%s bottle of wine\n' "$(calc "$n1" "n / 1000 * 1301")" ;;
                202) printf '%s bottle of vodka\n' "$(calc "$n1" "n / 1000 * 1626")" ;;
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
                *)   printf 'We had a problem with the data types you entered!\n' ;;
            esac
            printf 'The CATEC thanks you for your inquiry!\n'
            ;;

        3)
            read -r -p 'Enter a value in km: ' n1
            printf '\nConversion options:\n'
            printf '\n 1- km - METRIC MEASURES \n 2- hm - METRIC MEASURES \n 3- dam - METRIC MEASURES \n 4- m - METRIC MEASURES \n 5- dm - METRIC MEASURES \n 6- cm - METRIC MEASURES \n 7- mm - METRIC MEASURES \n 8- micron - METRIC MEASURES \n 9- nm - METRIC MEASURES \n 10- Å - METRIC MEASURES \n 11- league - USA AND ENGLAND \n 12- mi - USA AND ENGLAND \n 13- land - USA AND ENGLAND \n 14- furlong - USA AND ENGLAND \n 15- bolt - USA AND ENGLAND \n 16- chain - USA AND ENGLAND \n 17- pole - USA AND ENGLAND \n 18- rd - USA AND ENGLAND \n 19- perch - USA AND ENGLAND \n 20- yd - USA AND ENGLAND \n 21- ft - USA AND ENGLAND \n 22- palm - USA AND ENGLAND \n 23- hand - USA AND ENGLAND \n 24- in - USA AND ENGLAND \n 25- line - USA AND ENGLAND \n 26- thousand - USA AND ENGLAND \n 27- microinch - USA AND ENGLAND\n'
            printf '\n 28- league - ENGLAND \n 29- mi - ENGLAND \n 30- land - ENGLAND \n 31- skein - ENGLAND \n 32- bolt - ENGLAND \n 33- shackle - ENGLAND \n 34- furlong - ENGLAND \n 35- current - ENGLAND \n 36- rope - ENGLAND \n 37- pole - ENGLAND \n 38- goad - ENGLAND \n 39- ell - ENGLAND \n 40- yd - ENGLAND \n 41- rithm - ENGLAND \n 42- cubit - ENGLAND \n 43- ft - ENGLAND \n 44- palm - ENGLAND \n 45- nail - ENGLAND \n 46- shaftment - ENGLAND \n 47- hd - ENGLAND \n 48- plm - ENGLAND \n 49- in - ENGLAND \n 50- finger - ENGLAND \n 51- digitus - ENGLAND \n 52- barley seeds - ENGLAND \n 53- poppy seeds - ENGLAND \n 54- line - ENGLAND \n 55- botton - ENGLAND \n 56- caliber - ENGLAND \n 57- thou - ENGLAND \n 58- thousand - ENGLAND\n'
            printf '\n 59- furlong - SURVEYING OF USA \n 60- Ramsden chain - engineering - SURVEYING OF USA \n 61- Gunter´s chain - surveyor - SURVEYING OF USA \n 62- Gurley current - SURVEYING OF USA \n 63- Gunter pole - SURVEYING OF USA \n 64- Gunter yard - SURVEYING OF USA \n 65- Ramsden link - SURVEYING OF USA \n 66- Gunter link - SURVEYING OF USA \n 67- Gurley link - SURVEYING OF USA \n 68- Gunter foot - SURVEYING OF USA\n'
            printf '\n 69- naut.leg - NAUTIC \n 70- naut.mi - NAUTIC \n 71- cbl - NAUTIC \n 72- fath - NAUTIC\n'
            printf '\n 73- north-american nautical mile - NAUTIC USA \n 74- north-american cable - NAUTIC USA \n 75- fath - NAUTIC USA\n'
            printf '\n 76- Admiralty sight - NAUTIC ENGLAND \n 77- Admiralty cable - NAUTIC ENGLAND\n'
            printf '\n 78- Argentine cuadra - SPAIN \n 79- Bolivian cuadra - SPAIN \n 80- Chilean cuadra - SPAIN \n 81- Colombian cuadra - SPAIN \n 82- Ecuadorian cuadra - SPAIN \n 83- cuadra of Nicaragua - SPAIN \n 84- cuadra of Paraguay - SPAIN \n 85- cuadra of Uruguay - SPAIN \n 86- Argentina rod - SPAIN \n 87- Brazil rod - SPAIN \n 88- Chile rod - SPAIN \n 89- Colombia rod - SPAIN \n 90- Costa Rica rod - SPAIN \n 91- Cuba rod - SPAIN \n 92- Dominican Republic rod - SPAIN \n 93- Ecuador rod - SPAIN \n 94- El Salvador rod - SPAIN \n 95- Guatemalan rod - SPAIN \n 96- Honduran rod - SPAIN \n 97- Mexican rod - SPAIN \n 98- Nicaraguan rod - SPAIN \n 99- Panamanian rod - SPAIN \n 100- Paraguayan rod - SPAIN \n 101- Peruvian rod - Peruvian - SPAIN \n 102- Peruvian rod - Spanish - SPAIN \n 103- Uruguayan rod - SPAIN \n 104- Sao Tome and Principe rod - SPAIN \n 105- Venezuelan rod - SPAIN\n'
            printf '\n 106- ri - JAPAN \n 107- cho - JAPAN \n 108- jo - JAPAN \n 109- hiro - JAPAN \n 110- ken - JAPAN \n 111- shaku - JAPAN \n 112- sun - JAPAN \n 113- bu - JAPAN \n 114- rin - JAPAN \n 115- mo - JAPAN\n'
            printf '\n 116- li - CHINA 1915#1930 \n 117- yin - CHINA 1915#1930 \n 118- zhang - CHINA 1915#1930 \n 119- bu - CHINA 1915#1930 \n 120- chi - CHINA 1915#1930 \n 121- cun - CHINA 1915#1930 \n 122- fen - CHINA 1915#1930 \n 123- li - CHINA 1915#1930 \n 124- hao - CHINA 1915#1930 \n 125- si - CHINA 1915#1930 \n 126- hu - CHINA 1915#1930\n'
            printf '\n 127- li - CHINA 1930#TODAY \n 128- dou - CHINA 1930#TODAY \n 129- sheng - CHINA 1930#TODAY \n 130- ge - CHINA 1930#TODAY \n 131- shao - CHINA 1930#TODAY \n 132- cuo - CHINA 1930#TODAY\n'
            printf '\n 133- cek - HONG KONG \n 134- tsun - HONG KONG \n 135- fan - HONG KONG\n'
            printf '\n 136- yot - THAILAND \n 137- sen - THAILAND \n 138- wa - THAILAND \n 139- sok - THAILAND \n 140- khuep - THAILAND \n 141- nio - THAILAND \n 142- krabiat - THAILAND\n'
            printf '\n 143- diopter - OPTIC\n'
            printf '\n 144- geographic mile - GERMANY GEOGRAPHIC\n'
            printf '\n 145- U - COMPUTER \n 146- HP - COMPUTER\n'
            printf '\n 147- paica - ATA \n 148- paica - PostScript - ATA \n 149- point - ATA \n 150- point - PostScript - ATA \n 151- px - ATA \n 152- twip - ATA \n'
            printf '\n 153- cicero - DIDOT \n 154- point - DIDOT \n'
            printf '\n 155- Parisian point - EUROPEAN SHOES\n'
            printf '\n 156- z - ASTRONOMY \n 157- pc - ASTRONOMY \n 158- lightyear - ASTRONOMY \n 159- au - ASTRONOMY \n 160- minute-light - ASTRONOMY \n 161- second-light - ASTRONOMY \n'
            printf '\n 162- microsecond-light - GRACE HOPPER \n 163- nanosecond-light - GRACE HOPPER \n 164- picosecond-light - GRACE HOPPER\n'
            printf '\n 165- L - NATURALS\n'
            printf '\n 166- iteru - EGYPT \n 167- knet - EGYPT \n 168- nbiw - EGYPT \n 169- meh niswt - EGYPT \n 170- meh nedjes - EGYPT \n 171- remen - EGYPT \n 172- djeser - EGYPT \n 173- pedj-aa - EGYPT \n 174- pedj-sheser - EGYPT \n 175- amem - EGYPT \n 176- deret - EGYPT \n 177- shesep - EGYPT \n 178- djeba - EGYPT \n'
            printf '\n 179- schoinos - GREECE \n 180- parasanges - GREECE \n 181- dolichos - GREECE \n 182- mílion - GREECE \n 183- hippikon - GREECE \n 184- diaulos - GREECE \n 185- stadion - GREECE \n 186- olympic stadion - GREECE \n 187- attic stadion - GREECE \n 188- ptolemaic stadion - GREECE \n 189- plethron - GREECE \n 190- hamma - GREECE \n 191- dekapous - GREECE \n 192- akaina - GREECE \n 193- kalamos - GREECE \n 194- orgyia - GREECE \n 195- diploun bēma - GREECE \n 196- haploun bēma - GREECE \n 197- pēchys - GREECE \n 198- pygōn - GREECE \n 199- pygmē - GREECE \n 200- pous - GREECE \n 201- spithamē - GREECE \n 202- orthodōron - GREECE \n 203- lichas - GREECE \n 204- hemipodion - GREECE \n 205- dichas - GREECE \n 206- dōron - GREECE \n 207- palaiste - GREECE \n 208- kondylos - GREECE \n 209- daktylos - GREECE\n'
            printf '\n 210- schœnus - ROME \n 211- leuga - ROME \n 212- mille passus - ROME \n 213- stadium - ROME \n 214- actus - ROME \n 215- decempada - ROME \n 216- pertica - ROME \n 217- passus - ROME \n 218- pes sestertius - ROME \n 219- gradus - ROME \n 220- cubitus - ROME \n 221- palmipes - ROME \n 222- pes - ROME \n 223- palmus major - ROME \n 224- palmus - ROME \n 225- uncia - ROME \n 226- pollex - ROME \n 227- digitus - ROME\n'
            printf '\n 228- legua de por grado - ANCIENT SPAIN \n 229- legua marina - ANCIENT SPAIN \n 230- legua - ANCIENT SPAIN \n 231- milla marina - ANCIENT SPAIN \n 232- milla - ANCIENT SPAIN \n 233- cuerda de Valencia - ANCIENT SPAIN \n 234- cuerda - ANCIENT SPAIN \n 235- estadal - ANCIENT SPAIN \n 236- braza - ANCIENT SPAIN \n 237- paso - ANCIENT SPAIN \n 238- vara - ANCIENT SPAIN \n 239- codo de ribera - ANCIENT SPAIN \n 240- codo - ANCIENT SPAIN \n 241- pie - ANCIENT SPAIN \n 242- palmo - ANCIENT SPAIN \n 243- coto - ANCIENT SPAIN \n 244- pulgada - ANCIENT SPAIN \n 245- linea - ANCIENT SPAIN \n 246- punto - ANCIENT SPAIN\n'
            printf '\n 247- braça - ANCIENT PORTUGAL \n 248- toesa - ANCIENT PORTUGAL \n 249- passo geométrico - ANCIENT PORTUGAL \n 250- vara - ANCIENT PORTUGAL \n 251- côvado - ANCIENT PORTUGAL \n 252- pé - ANCIENT PORTUGAL \n 253- palmo de craveira - ANCIENT PORTUGAL \n 254- polegada - ANCIENT PORTUGAL \n 255- linha - ANCIENT PORTUGAL \n 256- ponto - ANCIENT PORTUGAL\n'
            printf '\n 257- lieue commune - ANCIENT FRANCE \n 258- lieue marine - ANCIENT FRANCE \n 259- lieue de post - ANCIENT FRANCE \n 260- lieue metrique - ANCIENT FRANCE \n 261- arpent - ANCIENT FRANCE \n 262- perche - ANCIENT FRANCE \n 263- toise - ANCIENT FRANCE \n 264- pied - ANCIENT FRANCE \n 265- pouce - ANCIENT FRANCE \n 266- line - ANCIENT FRANCE\n'
            printf '\n 267- mile - ANCIENT RUSSIA \n 268- verst - ANCIENT RUSSIA \n 269- mezhevaya verst - ANCIENT RUSSIA \n 270- kosaya sazhen - ANCIENT RUSSIA \n 271- sazhen - ANCIENT RUSSIA \n 272- makhovaya sazhen - ANCIENT RUSSIA \n 273- arshin - ANCIENT RUSSIA \n 274- lokot - ANCIENT RUSSIA \n 275- foot - ANCIENT RUSSIA \n 276- pyad - ANCIENT RUSSIA \n 277- vershok - ANCIENT RUSSIA \n 278- inch - ANCIENT RUSSIA \n 279- line - ANCIENT RUSSIA\n'
            printf '\n 280- meile - ANCIENT PRUSSIA \n 281- ruthe - ANCIENT PRUSSIA \n 282- elle - ANCIENT PRUSSIA \n 283- fuss - ANCIENT PRUSSIA \n 284- zoll - ANCIENT PRUSSIA \n 285- linie - ANCIENT PRUSSIA\n'
            printf '\n 286- meile - ANCIENT AUSTRIA \n 287- ruthe - ANCIENT AUSTRIA \n 288- klafner - ANCIENT AUSTRIA \n 289- fuss - ANCIENT AUSTRIA \n 290- zoll - ANCIENT AUSTRIA \n 291- linie - ANCIENT AUSTRIA \n 292- punkt - ANCIENT AUSTRIA\n'
            printf '\n 293- nymil - ANCIENT SWEDEN \n 294- milha - ANCIENT SWEDEN \n 295- fjärdingsväg - ANCIENT SWEDEN \n 296- rev before 1855 - ANCIENT SWEDEN \n 297- rev after 1855 - ANCIENT SWEDEN \n 298- stång - ANCIENT SWEDEN \n 299- famn - ANCIENT SWEDEN \n 300- aln - ANCIENT SWEDEN \n 301- fot - ANCIENT SWEDEN \n 302- kvarter - ANCIENT SWEDEN \n 303- tvärhand - ANCIENT SWEDEN \n 304- tum before 1855 - ANCIENT SWEDEN \n 305- tum after 1855 - ANCIENT SWEDEN \n 306- linje before 1855 - ANCIENT SWEDEN \n 307- linje after 1855 - ANCIENT SWEDEN\n'
            printf '\n 308- cubit - BIBLE \n 309- palm - BIBLE \n 310- tephach - BIBLE \n 311- etzbah - BIBLE\n'

            read -r -p $'\nYou want to convert km to which unit? ' opcao
            opcao="${opcao// /}"

            case "$opcao" in
                1)   printf '%s km\n' "$(calc "$n1" "n")" ;;
                2)   printf '%s hm\n' "$(calc "$n1" "n * 10")" ;;
                3)   printf '%s dam\n' "$(calc "$n1" "n * 100")" ;;
                4)   printf '%s m\n' "$(calc "$n1" "n * 1000")" ;;
                5)   printf '%s dm\n' "$(calc "$n1" "n * 10000")" ;;
                6)   printf '%s cm\n' "$(calc "$n1" "n * 100000")" ;;
                7)   printf '%s mm\n' "$(calc "$n1" "n * 1000000")" ;;
                8)   printf '%s micron\n' "$(calc "$n1" "n * 1000000000")" ;;
                9)   printf '%s nm\n' "$(calc "$n1" "n * 1000000000000")" ;;
                10)  printf '%s Å\n' "$(calc "$n1" "n * 10000000000000")" ;;
                11)  printf '%s league\n' "$(calc "$n1" "n / 10000 * 2071")" ;;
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
                22)  printf '%s palm\n' "$(calc "$n1" "n * 4374")" ;;
                23)  printf '%s hand\n' "$(calc "$n1" "n * 9843")" ;;
                24)  printf '%s in\n' "$(calc "$n1" "n * 39370")" ;;
                25)  printf '%s line\n' "$(calc "$n1" "n * 472441")" ;;
                26)  printf '%s thousand\n' "$(calc "$n1" "n * 39370079")" ;;
                27)  printf '%s microinch\n' "$(calc "$n1" "n * 39370078740")" ;;
                28)  printf '%s league\n' "$(calc "$n1" "n / 10000 * 2071")" ;;
                29)  printf '%s mi\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                30)  printf '%s land\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                31)  printf '%s skein\n' "$(calc "$n1" "n / 1000 * 9113")" ;;
                32)  printf '%s bolt\n' "$(calc "$n1" "n / 100 * 2734")" ;;
                33)  printf '%s shackle\n' "$(calc "$n1" "n / 100 * 3645")" ;;
                34)  printf '%s furlong\n' "$(calc "$n1" "n / 1000 * 4971")" ;;
                35)  printf '%s current\n' "$(calc "$n1" "n / 100 * 4971")" ;;
                36)  printf '%s rope\n' "$(calc "$n1" "n * 164")" ;;
                37)  printf '%s pole\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                38)  printf '%s goad\n' "$(calc "$n1" "n / 10 * 7291")" ;;
                39)  printf '%s ell\n' "$(calc "$n1" "n / 10 * 8749")" ;;
                40)  printf '%s yd\n' "$(calc "$n1" "n * 1094")" ;;
                41)  printf '%s rithm\n' "$(calc "$n1" "n * 1312")" ;;
                42)  printf '%s cubit\n' "$(calc "$n1" "n * 2187")" ;;
                43)  printf '%s ft\n' "$(calc "$n1" "n * 3281")" ;;
                44)  printf '%s palm\n' "$(calc "$n1" "n * 4374")" ;;
                45)  printf '%s nail\n' "$(calc "$n1" "n * 4374")" ;;
                46)  printf '%s shaftment\n' "$(calc "$n1" "n * 6562")" ;;
                47)  printf '%s hd\n' "$(calc "$n1" "n * 9843")" ;;
                48)  printf '%s plm\n' "$(calc "$n1" "n * 13123")" ;;
                49)  printf '%s in\n' "$(calc "$n1" "n * 39370")" ;;
                50)  printf '%s finger\n' "$(calc "$n1" "n * 44994")" ;;
                51)  printf '%s digitus\n' "$(calc "$n1" "n * 52494")" ;;
                52)  printf '%s barley grains\n' "$(calc "$n1" "n * 118110")" ;;
                53)  printf '%s poppy seeds\n' "$(calc "$n1" "n * 472441")" ;;
                54)  printf '%s line\n' "$(calc "$n1" "n * 472441")" ;;
                55)  printf '%s button\n' "$(calc "$n1" "n * 472441")" ;;
                56)  printf '%s caliber\n' "$(calc "$n1" "n * 3937015")" ;;
                57)  printf '%s thou\n' "$(calc "$n1" "n * 39370147")" ;;
                58)  printf '%s thousand\n' "$(calc "$n1" "n * 39370147")" ;;
                59)  printf '%s furlong\n' "$(calc "$n1" "n / 1000 * 4971")" ;;
                60)  printf '%s Ramsden chain - engineering\n' "$(calc "$n1" "n / 100 * 3281")" ;;
                61)  printf '%s Gunter´s chain - surveyo\n' "$(calc "$n1" "n / 100 * 4971")" ;;
                62)  printf '%s Gurley chain\n' "$(calc "$n1" "n / 100 * 9942")" ;;
                63)  printf '%s Gunter pole\n' "$(calc "$n1" "n / 10 * 1988")" ;;
                64)  printf '%s Gunter yard\n' "$(calc "$n1" "n * 1094")" ;;
                65)  printf '%s Ramsden link\n' "$(calc "$n1" "n * 3281")" ;;
                66)  printf '%s Gunter link\n' "$(calc "$n1" "n * 4971")" ;;
                67)  printf '%s Gurley link\n' "$(calc "$n1" "n * 4971")" ;;
                68)  printf '%s Gunter foot\n' "$(calc "$n1" "n * 3281")" ;;
                69)  printf '%s naut.leg\n' "$(calc "$n1" "n / 100 * 18")" ;;
                70)  printf '%s naut.mi\n' "$(calc "$n1" "n / 100 * 54")" ;;
                71)  printf '%s cbl\n' "$(calc "$n1" "n / 10 * 54")" ;;
                72)  printf '%s fath\n' "$(calc "$n1" "n / 10 * 5468")" ;;
                73)  printf '%s north-american nautical mile\n' "$(calc "$n1" "n / 10000 * 5396")" ;;
                74)  printf '%s north-american cable\n' "$(calc "$n1" "n / 1000 * 4557")" ;;
                75)  printf '%s fath\n' "$(calc "$n1" "n / 10 * 5468")" ;;
                76)  printf '%s Admiralty sight\n' "$(calc "$n1" "n / 10000 * 5396")" ;;
                77)  printf '%s Admiralty cable\n' "$(calc "$n1" "n / 1000 * 5396")" ;;
                78)  printf '%s Argentine cuadra\n' "$(calc "$n1" "n / 1000 * 7698")" ;;
                79)  printf '%s Bolivian cuadra\n' "$(calc "$n1" "n * 10")" ;;
                80)  printf '%s Chilean cuadra\n' "$(calc "$n1" "n / 1000 * 7975")" ;;
                81)  printf '%s Colombian cuadra\n' "$(calc "$n1" "n / 10 * 125")" ;;
                82)  printf '%s Ecuadorian cuadra\n' "$(calc "$n1" "n / 10 * 119")" ;;
                83)  printf '%s Nicaraguan cuadra\n' "$(calc "$n1" "n / 10 * 119")" ;;
                84)  printf '%s Paraguayan cuadra\n' "$(calc "$n1" "n / 100 * 1154")" ;;
                85)  printf '%s Uruguayan cuadra\n' "$(calc "$n1" "n / 100 * 1164")" ;;
                86)  printf '%s Argentine rod\n' "$(calc "$n1" "n * 1155")" ;;
                87)  printf '%s Brazilian rod\n' "$(calc "$n1" "n / 10 * 9091")" ;;
                88)  printf '%s Chilean rod\n' "$(calc "$n1" "n * 1196")" ;;
                89)  printf '%s Colombian rod\n' "$(calc "$n1" "n * 1250")" ;;
                90)  printf '%s Costa Rican rod\n' "$(calc "$n1" "n * 1196")" ;;
                91)  printf '%s Cuban rod\n' "$(calc "$n1" "n * 1179")" ;;
                92)  printf '%s Dominican Republic rod\n' "$(calc "$n1" "n * 1196")" ;;
                93)  printf '%s Ecuadorian rod\n' "$(calc "$n1" "n * 1190")" ;;
                94)  printf '%s Salvadoran rod\n' "$(calc "$n1" "n * 1193")" ;;
                95)  printf '%s Guatemalan rod\n' "$(calc "$n1" "n * 1190")" ;;
                96)  printf '%s Honduran rod\n' "$(calc "$n1" "n * 1198")" ;;
                97)  printf '%s Mexican rod\n' "$(calc "$n1" "n * 1193")" ;;
                98)  printf '%s Nicaraguan rod\n' "$(calc "$n1" "n * 1190")" ;;
                99)  printf '%s Panamanian rod\n' "$(calc "$n1" "n * 1250")" ;;
                100) printf '%s Paraguayan rod\n' "$(calc "$n1" "n * 1151")" ;;
                101) printf '%s Peruvian rod - Peruvian\n' "$(calc "$n1" "n * 1193")" ;;
                102) printf '%s Peruvian rod - Spanish\n' "$(calc "$n1" "n * 1196")" ;;
                103) printf '%s Uruguayan rod\n' "$(calc "$n1" "n * 1164")" ;;
                104) printf '%s Sao Tome e Principe rod\n' "$(calc "$n1" "n * 1190")" ;;
                105) printf '%s Venezuelan rod\n' "$(calc "$n1" "n * 1196")" ;;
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
                143) printf '%s diopter\n' "$(calc "$n1" "n / 1000")" ;;
                144) printf '%s geographic mile\n' "$(calc "$n1" "n / 10000 * 1348")" ;;
                145) printf '%s U\n' "$(calc "$n1" "n * 22497")" ;;
                146) printf '%s HP\n' "$(calc "$n1" "n * 196850")" ;;
                147) printf '%s paica\n' "$(calc "$n1" "n * 236220")" ;;
                148) printf '%s paica - PostScript\n' "$(calc "$n1" "n * 236220")" ;;
                149) printf '%s point\n' "$(calc "$n1" "n * 2834646")" ;;
                150) printf '%s point - PostScript\n' "$(calc "$n1" "n * 2834646")" ;;
                151) printf '%s px\n' "$(calc "$n1" "n * 3779528")" ;;
                152) printf '%s twip\n' "$(calc "$n1" "n * 56692913")" ;;
                153) printf '%s cicero Didot\n' "$(calc "$n1" "n * 221648")" ;;
                154) printf '%s point Didot\n' "$(calc "$n1" "n * 2659776")" ;;
                155) printf '%s Parisian point\n' "$(calc "$n1" "n * 150000")" ;;
                156) printf '%s z\n' "$(calc "$n1" "n / 1e27 * 7676")" ;;
                157) printf '%s pc\n' "$(calc "$n1" "n / 1e17 * 3241")" ;;
                158) printf '%s lightyear\n' "$(calc "$n1" "n / 1e16 * 1057")" ;;
                159) printf '%s au\n' "$(calc "$n1" "n / 1e12 * 6685")" ;;
                160) printf '%s minute-light\n' "$(calc "$n1" "n / 1e11 * 5559")" ;;
                161) printf '%s second-light\n' "$(calc "$n1" "n / 1000000000 * 3336")" ;;
                162) printf '%s microsecond-light\n' "$(calc "$n1" "n * 3336")" ;;
                163) printf '%s nanosecond-light\n' "$(calc "$n1" "n * 3336")" ;;
                164) printf '%s picosecond-light\n' "$(calc "$n1" "n * 3335641")" ;;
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
                186) printf '%s olympic stadion\n' "$(calc "$n1" "n / 1000 * 5201")" ;;
                187) printf '%s attic stadion\n' "$(calc "$n1" "n / 1000 * 5406")" ;;
                188) printf '%s ptolemaic stadion\n' "$(calc "$n1" "n / 1000 * 5405")" ;;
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
                266) printf '%s ligne\n' "$(calc "$n1" "n * 443295")" ;;
                267) printf '%s milha\n' "$(calc "$n1" "n / 10000 * 1339")" ;;
                268) printf '%s verst\n' "$(calc "$n1" "n / 10000 * 9374")" ;;
                269) printf '%s mezhevaya verst\n' "$(calc "$n1" "n / 10000 * 4687")" ;;
                270) printf '%s kosaya sazhen\n' "$(calc "$n1" "n / 10 * 4032")" ;;
                271) printf '%s sazhen\n' "$(calc "$n1" "n / 10 * 4687")" ;;
                272) printf '%s makhovaya sazhen\n' "$(calc "$n1" "n / 10 * 5682")" ;;
                273) printf '%s arshin\n' "$(calc "$n1" "n * 1406")" ;;
                274) printf '%s lokot\n' "$(calc "$n1" "n * 2381")" ;;
                275) printf '%s foot\n' "$(calc "$n1" "n * 3281")" ;;
                276) printf '%s pyad\n' "$(calc "$n1" "n * 5624")" ;;
                277) printf '%s vershok\n' "$(calc "$n1" "n * 22497")" ;;
                278) printf '%s inch\n' "$(calc "$n1" "n * 39370")" ;;
                279) printf '%s line\n' "$(calc "$n1" "n * 393701")" ;;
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
                294) printf '%s milha\n' "$(calc "$n1" "n / 100000 * 9356")" ;;
                295) printf '%s fjärdingsväg\n' "$(calc "$n1" "n / 10000 * 3742")" ;;
                296) printf '%s rev before 1855\n' "$(calc "$n1" "n / 100 * 2105")" ;;
                297) printf '%s rev after 1855\n' "$(calc "$n1" "n / 100 * 3368")" ;;
                298) printf '%s stång\n' "$(calc "$n1" "n / 10 * 2105")" ;;
                299) printf '%s famn\n' "$(calc "$n1" "n / 10 * 5614")" ;;
                300) printf '%s aln\n' "$(calc "$n1" "n * 1684")" ;;
                301) printf '%s fot\n' "$(calc "$n1" "n * 3368")" ;;
                302) printf '%s kvarter\n' "$(calc "$n1" "n * 6736")" ;;
                303) printf '%s tvärhand\n' "$(calc "$n1" "n * 10104")" ;;
                304) printf '%s tum before 1855\n' "$(calc "$n1" "n * 40418")" ;;
                305) printf '%s tum after 1855\n' "$(calc "$n1" "n * 33681")" ;;
                306) printf '%s linje before 1855\n' "$(calc "$n1" "n * 485012")" ;;
                307) printf '%s linje after 1855\n' "$(calc "$n1" "n * 404176")" ;;
                308) printf '%s cubit\n' "$(calc "$n1" "n * 2187")" ;;
                309) printf '%s palm\n' "$(calc "$n1" "n * 4374")" ;;
                310) printf '%s tephach\n' "$(calc "$n1" "n * 13123")" ;;
                311) printf '%s etzbah\n' "$(calc "$n1" "n * 52493")" ;;
                *)   printf 'We had a problem with the data types you entered!\n' ;;
            esac
            printf 'The CATEC thanks you for your inquiry!\n'
            ;;

        4)
            read -r -p 'Enter a value in kg: ' n1
            printf '\nConversion options:\n'
            printf '\n 1- kT = Quilotonne (t) - COMMOM \n 2- T = Tonne (t) - COMMOM \n 3- kg = Kilogram (kg) - COMMOM \n 4- g = Gram (g) - COMMOM \n 5- cg = Centigram (cg) - COMMOM \n 6- mg = Milligram (mg) - COMMOM \n 7- mcg = Microgram (mcg) - COMMOM \n 8- N = Newton (N) - COMMOM \n 9- kN = Kilonewton (kN) - COMMOM \n 10- ct = Carat (ct) - COMMOM \n 11- metric centner = Metric centner - COMMOM \n 12- metric yard = Metric yard - COMMOM \n 13- amu = Atomic mass unit (amu) - COMMOM \n 14- M = Molar mass (M) - COMMOM\n'
            printf '\n 15- lb = Pound (lb) - APOTHECARIES \n 16- ounce = Ounce (oz) - APOTHECARIES \n 17- dram = Dram (dr) - APOTHECARIES \n 18- scruple = Scruple (scr) - APOTHECARIES \n 19- grain = Grain (gr) - APOTHECARIES\n'
            printf '\n 20- lb = Pound (lb) - TROY \n 21- ozt = Ounce troy (ozt) - TROY \n 22- dwt = Pennyweight (dwt) - TROY \n 23- ct = Carat (ct) - TROY \n 24- grain = Grain (gr) - TROY \n 25- mite = Mite (mite) - TROY \n 26- doite = Doite (doit) - TROY\n'
            printf '\n 27- Long T ENGLAND = Long ton (Long T) - AVOIRDUPOIS \n 28- USA short ton = Short ton (short T) - AVOIRDUPOIS \n 29- klb Mass = Kilolibra (klb) - AVOIRDUPOIS \n 30- long yard UNITED KINGDOM = Long yard (long yard) - AVOIRDUPOIS \n 31- British centner = British centner (centner) - AVOIRDUPOIS \n 32- USA short yard = Short yard (short yard) - AVOIRDUPOIS \n 33- st = Stone (st) - AVOIRDUPOIS \n 34- lb = Pound (lb) - AVOIRDUPOIS \n 35- oz = Ounce (oz) - AVOIRDUPOIS \n 36- dr = Dram (dr) - AVOIRDUPOIS \n 37- gr = Grain (gr) - AVOIRDUPOIS\n'
            printf '\n 38- @ = Arroba (@) - PORTUGAL \n 39- T = Tonelada (T) - PORTUGAL \n 40- quintal = Quintal (quintal) - PORTUGAL \n 41- arrátel = Arrátel (arrátel) - PORTUGAL \n 42- quarta = Quarta (quarta) - PORTUGAL \n 43- onça = Onça (onça) - PORTUGAL \n 44- oitava = Oitava (oitava) - PORTUGAL \n 45- escrópulo = Escrópulo (escrópulo) - PORTUGAL \n 46- grão = Grão (grão) - PORTUGAL\n'
            printf '\n 47- T = Ton (T) - SPAIN \n 48- bushel of wheat = Bushel of wheat (bushel of wheat) - SPAIN \n 49- rye bushel = Rye bushel (rye bushel) - SPAIN \n 50- bushel of barley = Bushel of barley (bushel of barley) - SPAIN \n 51- yard = Yard (yard) - SPAIN \n 52- @ = Arroba (@) - SPAIN \n 53- £ = Pound (£) - SPAIN \n 54- marco = Marco (marco) - SPAIN \n 55- cuarterón = Cuarterón (cuarterón) - SPAIN \n 56- ounce = Ounce (ounce) - SPAIN \n 57- octave = Octave (octave) - SPAIN \n 58- adame = Adame (adame) - SPAIN \n 59- grain = Grain (grain) - SPAIN\n'
            printf '\n 60- yard = Yard (yard) - FRANCE \n 61- £ = Pound (£) - FRANCE\n'
            printf '\n 62- berkovets = Berkovets (berkovets) - RUSSIA \n 63- pud = Pud (pud) - RUSSIA \n 64- £ = Pound (£) - RUSSIA \n 65- lot = Lot (lot) - RUSSIA \n 66- zolotnik = Zolotnik (zolotnik) - RUSSIA \n 67- dolya = Dolya (dolya) - RUSSIA\n'
            printf '\n 68- schiffspfund = Schiffspfund (schiffspfund) - PRUSSIA \n 69- doppelzentner = Doppelzentner (doppelzentner) - PRUSSIA \n 70- zentner = Zentner (zentner) - PRUSSIA \n 71- stain = Stain (stain) - PRUSSIA \n 72- pfund = Pfund (pfund) - PRUSSIA \n 73- mark = Mark (mark) - PRUSSIA \n 74- unze = Unze (unze) - PRUSSIA \n 75- loth = Loth (loth) - PRUSSIA \n 76- quentchen = Quentchen (quentchen) - PRUSSIA \n 77- quint = Quint (quint) - PRUSSIA \n 78- pfennig = Pfennig (pfennig) - PRUSSIA \n 79- gran = Gran (gran) - PRUSSIA\n'
            printf '\n 80- kauch = Kauch (kauch) - AUSTRIA \n 81- saum = Saum (saum) - AUSTRIA \n 82- zentner = Zentner (zentner) - AUSTRIA \n 83- stain = Stain (stain) - AUSTRIA \n 84- pfund = Pfund (pfund) - AUSTRIA \n 85- mark = Mark (mark) - AUSTRIA \n 86- vierding = Vierding (vierding) - AUSTRIA \n 87- unze = Unze (unze) - AUSTRIA \n 88- loth = Loth (loth) - AUSTRIA \n 89- quentchen = Quentchen (quentchen) - AUSTRIA \n 90- denzt = Denzt (denzt) - AUSTRIA\n'
            printf '\n 91- skeppspund = Skeppspund (skeppspund) - SWEDEN \n 92- lispund = Lispund (lispund) - SWEDEN \n 93- bismerpund = Bismerpund (bismerpund) - SWEDEN \n 94- skålpund = Skålpund (skålpund) - SWEDEN \n 95- mark = Mark (mark) - SWEDEN \n 96- ort = Ort (ort) - SWEDEN\n'
            printf '\n 97- jin = Jin (jin) - CHINA 1915#1930 \n 98- liang = Liang (liang) - CHINA 1915#1930 \n 99- qian = Qian (qian) - CHINA 1915#1930 \n 100- fen = Fen (fen) - CHINA 1915#1930 \n 101- li = Li (li) - CHINA 1915#1930 \n 102- hao = Hao (hao) - CHINA 1915#1930\n'
            printf '\n 103- dan = Dan (dan) - CHINA 1930#1959 \n 104- jin = Jin (jin) - CHINA 1930#1959 \n 105- liang = Liang (liang) - CHINA 1930#1959 \n 106- qian = Qian (qian) - CHINA 1930#1959 \n 107- fen = Fen (fen) - CHINA 1930#1959 \n 108- li = Li (li) - CHINA 1930#1959 \n 109- hao = Hao (hao) - CHINA 1930#1959 \n 110- si = Si (si) - CHINA 1930#1959\n'
            printf '\n 111- dan = Dan (dan) - CHINA 1959#TODAY \n 112- jin = Jin (jin) - CHINA 1959#TODAY \n 113- liang = Liang (liang) - CHINA 1959#TODAY \n 114- qian = Qian (qian) - CHINA 1959#TODAY \n 115- fen = Fen (fen) - CHINA 1959#TODAY \n 116- li = Li (li) - CHINA 1959#TODAY \n 117- hao = Hao (hao) - CHINA 1959#TODAY \n 118- si = Si (si) - CHINA 1959#TODAY \n 119- hu = Hu (hu) - CHINA 1959#TODAY\n'
            printf '\n 120- T short - USA \n 121- lb = Pound (lb) - USA \n 122- oz = Ounce (oz) - USA\n'
            printf '\n 123- picul - HONG KONG \n 124- catty - HONG KONG \n 125- tael - HONG KONG \n 126- mace - HONG KONG \n 127- candareen - HONG KONG \n 128- tael troy - HONG KONG \n 129- mace troy - HONG KONG \n 130- candareen troy - HONG KONG\n'
            printf '\n 131- kan - JAPAN \n 132- kin - JAPAN \n 133- nyakume - JAPAN \n 134- monnme - JAPAN \n 135- fun - JAPAN\n'
            printf '\n 136- candy - INDIA \n 137- maund - INDIA \n 138- dhurra - INDIA \n 139- halk - INDIA \n 140- sèr - INDIA \n 141- powa - INDIA \n 142- chittak - INDIA \n 143- parah - INDIA \n 144- tank - INDIA \n 145- tolä - INDIA \n 146- māshā - INDIA \n 147- rattī - INDIA\n'
            printf '\n 148- hap - THAILAND \n 149- chang - THAILAND \n 150- tamlueng - THAILAND \n 151- baht - THAILAND \n 152- baht gold - THAILAND \n 153- mayon - THAILAND \n 154- salueng - THAILAND \n 155- fueang - THAILAND \n 156- seek - THAILAND \n 157- siao - THAILAND \n 158- ath - THAILAND \n 159- solos - THAILAND \n 160- bia - THAILAND\n'
            printf '\n 161- £ - ROME \n 162- ounce - ROME \n 163- demiounce - ROME \n 164- duella - ROME \n 165- sicílico - ROME \n 166- sextula - ROME \n 167- dracma - ROME \n 168- semisextula - ROME \n 169- scruple - ROME \n 170- óbolo - ROME \n 171- síliqua - ROME \n 172- deunx - ROME \n 173- dextans - ROME \n 174- dodrans - ROME \n 175- bes - ROME \n 176- septunx - ROME \n 177- semisse - ROME \n 178- quincunx - ROME \n 179- triente - ROME \n 180- quadrante - ROME \n 181- terúncio - ROME \n 182- sextante - ROME \n 183- sescúncia - ROME\n'
            printf '\n 184- talent - EGINETIC GREECE \n 185- mina - EGINETIC GREECE \n 186- decadracma - EGINETIC GREECE \n 187- tetradracma - EGINETIC GREECE \n 188- didracma - EGINETIC GREECE \n 189- estáter - EGINETIC GREECE \n 190- dracma - EGINETIC GREECE \n 191- tetróbolo - EGINETIC GREECE \n 192- trióbolo - EGINETIC GREECE \n 193- dióbolo - EGINETIC GREECE \n 194- óbolo - EGINETIC GREECE \n 195- tritartemorion - EGINETIC GREECE \n 196- hemióbolo - EGINETIC GREECE \n 197- trihemitetartemorion - EGINETIC GREECE \n 198- tetartemorion - EGINETIC GREECE \n 199- hemitetartemorion - EGINETIC GREECE\n'
            printf '\n 200- talent - ATTIC GREECE \n 201- mina - ATTIC GREECE \n 202- decadracma - ATTIC GREECE \n 203- tetradracma - ATTIC GREECE \n 204- didracma - ATTIC GREECE \n 205- estáter - ATTIC GREECE \n 206- dracma - ATTIC GREECE \n 207- tetróbolo - ATTIC GREECE \n 208- trióbolo - ATTIC GREECE \n 209- dióbolo - ATTIC GREECE \n 210- óbolo - ATTIC GREECE \n 211- tritartemorion - ATTIC GREECE \n 212- hemióbolo - ATTIC GREECE \n 213- trihemitetartemorion - ATTIC GREECE \n 214- tetartemorion - ATTIC GREECE \n 215- hemitetartemorion - ATTIC GREECE\n'
            printf '\n 216- metical - FAITH BAHÁ´I \n 217- nakhud - FAITH BAHÁ´I\n'
            printf '\n 218- talent - BIBLE \n 219- mina - BIBLE \n 220- siclo - BIBLE \n 221- pim - BIBLE \n 222- beca - BIBLE \n 223- gera - BIBLE\n'

            read -r -p $'\nYou want to convert kg to which unit? ' opcao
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
                11)  printf '%s metric centner\n' "$(calc "$n1" "n / 100")" ;;
                12)  printf '%s metric yard\n' "$(calc "$n1" "n / 100")" ;;
                13)  printf '%s amu\n' "$(calc "$n1" "n * 6.02214129011674e26")" ;;
                14)  printf '%s M\n' "$(calc "$n1" "n * 45945087")" ;;
                15)  printf '%s lb\n' "$(calc "$n1" "n / 1000 * 2679")" ;;
                16)  printf '%s ounce\n' "$(calc "$n1" "n / 100 * 3215")" ;;
                17)  printf '%s dram\n' "$(calc "$n1" "n / 10 * 2572")" ;;
                18)  printf '%s scruple\n' "$(calc "$n1" "n / 10 * 7716")" ;;
                19)  printf '%s grain\n' "$(calc "$n1" "n * 15432")" ;;
                20)  printf '%s lb\n' "$(calc "$n1" "n / 1000 * 2679")" ;;
                21)  printf '%s ozt\n' "$(calc "$n1" "n / 100 * 3215")" ;;
                22)  printf '%s dwt\n' "$(calc "$n1" "n * 643")" ;;
                23)  printf '%s ct\n' "$(calc "$n1" "n * 4878")" ;;
                24)  printf '%s grain\n' "$(calc "$n1" "n * 15432")" ;;
                25)  printf '%s mite\n' "$(calc "$n1" "n * 308647")" ;;
                26)  printf '%s doite\n' "$(calc "$n1" "n * 7407532")" ;;
                27)  printf '%s long T ENGLAND\n' "$(calc "$n1" "n / 10000000 * 9842")" ;;
                28)  printf '%s short T USA\n' "$(calc "$n1" "n / 1000000 * 1102")" ;;
                29)  printf '%s klb Mass\n' "$(calc "$n1" "n / 1000000 * 2205")" ;;
                30)  printf '%s long yard UNITED KINGDOM\n' "$(calc "$n1" "n / 100000 * 1968")" ;;
                31)  printf '%s British centner\n' "$(calc "$n1" "n / 100000 * 1968")" ;;
                32)  printf '%s short yard USA\n' "$(calc "$n1" "n / 100000 * 2205")" ;;
                33)  printf '%s st\n' "$(calc "$n1" "n / 10000 * 1575")" ;;
                34)  printf '%s lb\n' "$(calc "$n1" "n / 1000 * 2205")" ;;
                35)  printf '%s oz\n' "$(calc "$n1" "n / 100 * 3527")" ;;
                36)  printf '%s dr\n' "$(calc "$n1" "n / 10 * 5644")" ;;
                37)  printf '%s gr\n' "$(calc "$n1" "n * 15432")" ;;
                38)  printf '%s @\n' "$(calc "$n1" "n / 100000 * 6808")" ;;
                39)  printf '%s T\n' "$(calc "$n1" "n / 100000 * 1261")" ;;
                40)  printf '%s quintal\n' "$(calc "$n1" "n / 100000 * 6808 / 4")" ;;
                41)  printf '%s arrátel\n' "$(calc "$n1" "n / 100000 * 6808 * 32")" ;;
                42)  printf '%s quarta\n' "$(calc "$n1" "n / 100000 * 6808 * 128")" ;;
                43)  printf '%s onça\n' "$(calc "$n1" "n / 100000 * 6808 * 512")" ;;
                44)  printf '%s oitava\n' "$(calc "$n1" "n / 100000 * 6808 * 4096")" ;;
                45)  printf '%s escrópulo\n' "$(calc "$n1" "n / 100000 * 6808 * 12288")" ;;
                46)  printf '%s grão\n' "$(calc "$n1" "n / 100000 * 6808 * 294912")" ;;
                47)  printf '%s T\n' "$(calc "$n1" "n / 1000000 * 3623")" ;;
                48)  printf '%s bushel of wheat\n' "$(calc "$n1" "n / 100000 * 3212")" ;;
                49)  printf '%s rye bushel\n' "$(calc "$n1" "n / 100000 * 2415")" ;;
                50)  printf '%s bushel of barley\n' "$(calc "$n1" "n / 100000 * 3105")" ;;
                51)  printf '%s yard\n' "$(calc "$n1" "n / 100000 * 3623")" ;;
                52)  printf '%s @\n' "$(calc "$n1" "n / 10000 * 1449")" ;;
                53)  printf '%s £\n' "$(calc "$n1" "n / 1000 * 2174")" ;;
                54)  printf '%s marco\n' "$(calc "$n1" "n / 1000 * 2174 * 2")" ;;
                55)  printf '%s cuarterón\n' "$(calc "$n1" "n / 1000 * 2174 * 4")" ;;
                56)  printf '%s ounce\n' "$(calc "$n1" "n / 1000 * 2174 * 16")" ;;
                57)  printf '%s octave\n' "$(calc "$n1" "n / 1000 * 2174 * 128")" ;;
                58)  printf '%s adame\n' "$(calc "$n1" "n / 1000 * 2174 * 256")" ;;
                59)  printf '%s grain\n' "$(calc "$n1" "n / 1000 * 2174 * 9216")" ;;
                60)  printf '%s yard\n' "$(calc "$n1" "n / 100000 * 2043")" ;;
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
                120) printf '%s T short\n' "$(calc "$n1" "n / 1000000 * 1102")" ;;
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
                152) printf '%s baht gold\n' "$(calc "$n1" "n / 100 * 6596")" ;;
                153) printf '%s mayon\n' "$(calc "$n1" "n / 100000 * 1667 * 8000")" ;;
                154) printf '%s salueng\n' "$(calc "$n1" "n / 100000 * 1667 * 16000")" ;;
                155) printf '%s fueang\n' "$(calc "$n1" "n / 100000 * 1667 * 32000")" ;;
                156) printf '%s seek\n' "$(calc "$n1" "n / 100000 * 1667 * 64000")" ;;
                157) printf '%s siao\n' "$(calc "$n1" "n / 100000 * 1667 * 128000")" ;;
                158) printf '%s ath\n' "$(calc "$n1" "n / 100000 * 1667 * 256000")" ;;
                159) printf '%s solos\n' "$(calc "$n1" "n / 100000 * 1667 * 512000")" ;;
                160) printf '%s bia\n' "$(calc "$n1" "n / 100000 * 1667 * 25600000")" ;;
                161) printf '%s £\n' "$(calc "$n1" "n / 100 * 3649 / 12")" ;;
                162) printf '%s onça\n' "$(calc "$n1" "n / 100 * 3649")" ;;
                163) printf '%s semionça\n' "$(calc "$n1" "n / 100 * 3649 * 2")" ;;
                164) printf '%s duella\n' "$(calc "$n1" "n / 100 * 3649 * 3")" ;;
                165) printf '%s sicílico\n' "$(calc "$n1" "n / 100 * 3649 * 4")" ;;
                166) printf '%s sextula\n' "$(calc "$n1" "n / 100 * 3649 * 6")" ;;
                167) printf '%s dracma\n' "$(calc "$n1" "n / 100 * 3649 * 8")" ;;
                168) printf '%s semisextula\n' "$(calc "$n1" "n / 100 * 3649 * 12")" ;;
                169) printf '%s scrople\n' "$(calc "$n1" "n / 100 * 3649 * 24")" ;;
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
                184) printf '%s talent\n' "$(calc "$n1" "n / 100000 * 2646")" ;;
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
                200) printf '%s talent\n' "$(calc "$n1" "n / 100000 * 3858")" ;;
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
                218) printf '%s talent\n' "$(calc "$n1" "n / 100000 * 2939")" ;;
                219) printf '%s mina\n' "$(calc "$n1" "n / 100000 * 2939 * 60")" ;;
                220) printf '%s siclo\n' "$(calc "$n1" "n / 100000 * 2939 * 3000")" ;;
                221) printf '%s pim\n' "$(calc "$n1" "n / 100000 * 2939 * 4500")" ;;
                222) printf '%s beca\n' "$(calc "$n1" "n / 100000 * 2939 * 6000")" ;;
                223) printf '%s gera\n' "$(calc "$n1" "n / 100000 * 2939 * 60000")" ;;
                *)   printf 'We had a problem with the data types you entered!\n' ;;
            esac
            printf 'The CATEC thanks you for your inquiry!\n'
            ;;

        5)
            read -r -p 'Enter a value in ºC: ' n1
            printf '\nConversion options:\n'
            printf '\n °F - Fahrenheit - NOWADAYS \n K - Kelvin - NOWADAYS \n °Re - Réaumur - NOWADAYS \n Θ - NOWADAYS \n °R - Rankine - HISTORY \n °N - Newton - HISTORY \n °Rø - Rømer - HISTORY \n °De - Delisle - HISTORY\n'
            read -r -p $'\nYou want to convert ºC to which unit? ' opcao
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
                *)          printf 'We had a problem with the data types you entered!\n' ;;
            esac
            printf 'The CATEC thanks you for your inquiry!\n'
            ;;

        6)
            read -r -p 'Enter a value in km/h: ' n1
            printf '\nConversion options:\n'
            printf '\n km/s - Kilometer per second - METRIC UNITS \n m/s - Meter per second - METRIC UNITS \n km/min - Kilometer per minute - METRIC UNITS \n m/min - Meter per minute - METRIC UNITS \n km/h - Kilometer per hour - METRIC UNITS \n m/h - Meter per hour - METRIC UNITS \n km/ano - Kilometer per year - METRIC UNITS \n m/ano - Meter per year - METRIC UNITS \n mi/s - Mile per second - USA AND UK \n ft/s - Foot per second - USA AND UK \n in/s - Inch per second - USA AND UK \n mi/min - Mile per minute - USA AND UK \n ft/min - Foot per minute - USA AND UK \n in/min - Inch per minute - USA AND UK \n mph - Mile per hour - USA AND UK \n ft/h - Foot per hour - USA AND UK \n in/h - Inch per hour - USA AND UK \n mi/ano - Mile per year - USA AND UK \n ft/ano - Foot per year - USA AND UK \n in/ano - Inch per year - USA AND UK \n min/km - Minutes per kilometer - RITHM \n s/km - Seconds per kilometer - RITHM \n s/100m - Seconds per 100 meters - RITHM \n min/mi - Minutes per mile - RITHM \n s/mi - Seconds per mile - RITHM \n s/100yds - Seconds per 100 yards - RITHM \n s/500m - Seconds per 500 meters - RITHM \n knot - Knot (nautical mile per hour) - NAUTICAL UNITS \n mi/h nautical - Nautical mile per hour - NAUTICAL UNITS \n speed of sound in air - Speed of sound in air - PHYSICS \n speed of light in vacuum - Speed of light in vacuum - PHYSICS\n'
            read -r -p $'\nYou want to convert km/h to which unit? ' opcao
            opcao="${opcao#"${opcao%%[![:space:]]*}"}"
            opcao="${opcao%"${opcao##*[![:space:]]}"}"

            case "$opcao" in
                "km/s")               printf '%s km/s\n' "$(calc "$n1" "n / 10000000 * 2778")" ;;
                "m/s")                printf '%s m/s\n' "$(calc "$n1" "n / 10000 * 2778")" ;;
                "km/min")             printf '%s km/min\n' "$(calc "$n1" "n / 100000 * 1667")" ;;
                "m/min")              printf '%s m/min\n' "$(calc "$n1" "n / 100 * 1667")" ;;
                "km/h")               printf '%s km/h\n' "$(calc "$n1" "n")" ;;
                "m/h")                printf '%s m/h\n' "$(calc "$n1" "n * 1000")" ;;
                "km/year")            printf '%s km/year\n' "$(calc "$n1" "n * 8766")" ;;
                "m/year")             printf '%s m/year\n' "$(calc "$n1" "n * 8765813")" ;;
                "mi/s")               printf '%s mi/s\n' "$(calc "$n1" "n / 10000000 * 1726")" ;;
                "ft/s")               printf '%s ft/s\n' "$(calc "$n1" "n / 10000 * 9113")" ;;
                "in/s")               printf '%s in/s\n' "$(calc "$n1" "n / 100 * 1094")" ;;
                "mi/min")             printf '%s mi/min\n' "$(calc "$n1" "n / 100000 * 1036")" ;;
                "ft/min")             printf '%s ft/min\n' "$(calc "$n1" "n / 100 * 5468")" ;;
                "in/min")             printf '%s in/min\n' "$(calc "$n1" "n / 10 * 6562")" ;;
                "mph")                printf '%s mph\n' "$(calc "$n1" "n / 10000 * 6214")" ;;
                "ft/h")               printf '%s ft/h\n' "$(calc "$n1" "n * 3281")" ;;
                "in/h")               printf '%s in/h\n' "$(calc "$n1" "n * 39370")" ;;
                "mi/year")            printf '%s mi/year\n' "$(calc "$n1" "n * 5447")" ;;
                "ft/year")            printf '%s ft/year\n' "$(calc "$n1" "n * 28759228")" ;;
                "in/year")            printf '%s in/year\n' "$(calc "$n1" "n * 345110740")" ;;
                "min/km")             printf '%s min/km\n' "$(calc "$n1" "n * 60 / n / n")" ;;
                "s/km")               printf '%s s/km\n' "$(calc "$n1" "n * 3600 / n / n")" ;;
                "s/100m")             printf '%s s/100m\n' "$(calc "$n1" "n * 360 / n / n")" ;;
                "min/mi")             printf '%s min/mi\n' "$(calc "$n1" "n / 100 * 9656 / n / n")" ;;
                "s/mi")               printf '%s s/mi\n' "$(calc "$n1" "n * 5794 / n / n")" ;;
                "s/100yds")           printf '%s s/100yds\n' "$(calc "$n1" "n / 10 * 3292 / n / n")" ;;
                "s/500m")             printf '%s s/500m\n' "$(calc "$n1" "n * 1800 / n / n")" ;;
                "knot")               printf '%s knot\n' "$(calc "$n1" "n / 100 * 54")" ;;
                "mi/h nautical")      printf '%s mi/h nautical\n' "$(calc "$n1" "n / 100 * 54")" ;;
                "speed of sound")     printf '%s speed of sound in air\n' "$(calc "$n1" "n / 1000000 * 817")" ;;
                "speed of light")     printf '%s speed of light in vacuum\n' "$(calc "$n1" "n / 1000000000000 * 926")" ;;
                *)                    printf 'We had a problem with the data types you entered!\n' ;;
            esac
            printf 'The CATEC thanks you for your inquiry!\n'
            ;;

        *)
            printf 'We had a problem with the data types you entered!\n'
            ;;
    esac

    printf 'Do you want to perform another search?\n'
    read -r -p $'Type [Yes] to proceed, otherwise the new search will not be performed\n> ' repetir
done

printf 'The CATEC thanks you for your inquiry!\n'