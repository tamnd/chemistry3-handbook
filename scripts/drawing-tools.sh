#!/usr/bin/env bash
# Install what `chb` needs to draw a figure, Tectonic, pdftocairo and the fonts of the book, on a runner of GitHub (Ubuntu, x86-64). Nothing happens
# when they are there.
set -euo pipefail

version="0.17.0" # the same as TECTONIC_VERSION in .github/workflows/

if ! command -v tectonic >/dev/null; then
  curl -fsSL --retry 3 -o /tmp/tectonic.tar.gz "https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%40${version}/tectonic-${version}-x86_64-unknown-linux-musl.tar.gz"
  sudo tar -xzf /tmp/tectonic.tar.gz -C /usr/local/bin
fi
if ! command -v pdftocairo >/dev/null; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq poppler-utils poppler-data # poppler-data: the Chinese letters of a picture
fi
# Tectonic brings a font when a document needs it. A figure of matplotlib takes the fonts from the cache of Tectonic, and with an empty cache it has
# other letters. So one small document brings them all first.
if ! find "${XDG_CACHE_HOME:-$HOME/.cache}/Tectonic" -name LibertinusMath-Regular.otf -print -quit 2>/dev/null | grep -q .; then
  dir="$(mktemp -d)"
  cat >"$dir/fonts.tex" <<'TEX'
\documentclass{article}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Italic,BoldFont=*-Bold,BoldItalicFont=*-BoldItalic]
\setsansfont{LibertinusSans}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Italic,BoldFont=*-Bold]
\setmathfont{LibertinusMath-Regular.otf}
\begin{document}
a \textit{a} \textbf{a} \textbf{\textit{a}} \textsf{a \textit{a} \textbf{a}} $a$
\end{document}
TEX
  tectonic -X compile "$dir/fonts.tex" >/dev/null
fi
