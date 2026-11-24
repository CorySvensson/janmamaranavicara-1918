#!/bin/sh
# 400-dpi crop for pass B. Usage: tools/crop_b.sh PAGE X Y W H NAME  (X,Y,W,H in 400-dpi pixels)
pdftoppm -f "$1" -l "$1" -r 400 -gray -png -singlefile -x "$2" -y "$3" -W "$4" -H "$5" source/scan.pdf "passB/crops/$6"
