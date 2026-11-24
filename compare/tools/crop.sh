#!/bin/sh
# crop.sh NAME SCANPAGE X Y W H : coordinates in 150-dpi pixels; writes a 600-dpi grayscale crop to compare/crops/NAME.png
set -e
n=$1; p=$2; x=$(($3*4)); y=$(($4*4)); w=$(($5*4)); h=$(($6*4))
pdftoppm -r 600 -gray -f "$p" -l "$p" -x $x -y $y -W $w -H $h -png -singlefile source/scan.pdf "compare/crops/$n"
