#!/bin/bash
# usage: render.sh <bookdir>  -> builds index.html and /tmp/<name>.pdf, prints pages
d=$1; n=$(basename $d)
cd /home/claude/books && PARTIAL=$PARTIAL python3 bookbuild.py $d | tail -1 || exit 1
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 --print-to-pdf=/tmp/$n.pdf file:///home/claude/books/$d/index.html 2>/dev/null
pdfinfo /tmp/$n.pdf | grep Pages
