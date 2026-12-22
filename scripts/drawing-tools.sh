#!/usr/bin/env bash
# Install what `chb` needs to draw a figure, Tectonic and pdftocairo, on a runner of GitHub (Ubuntu, x86-64). Nothing happens when they are there.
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
