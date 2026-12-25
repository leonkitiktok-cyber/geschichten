#!/bin/bash
# Einmal pro Sitzung: Bibliotheken, Schriften, Stimme (CC0) und Pruef-Modell laden
set -e; cd "$(dirname "$0")/engine"; mkdir -p modelle ~/.fonts; cp fonts/*.ttf ~/.fonts/; fc-cache -f
pip install --break-system-packages -q piper-tts cairocffi soundfile opencv-python-headless scipy numpy onnx sherpa-onnx
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
if [ ! -f modelle/v.onnx ]; then curl -sSfL $R/tts-models/vits-piper-de_DE-thorsten_emotional-medium.tar.bz2 | tar xj -C modelle
 cp modelle/vits-piper-de_DE-thorsten_emotional-medium/*.onnx modelle/v.onnx; cp modelle/vits-piper-de_DE-thorsten_emotional-medium/*.onnx.json modelle/v.onnx.json; python3 -m piper.patch_voice_with_alignment modelle/v.onnx; fi
[ -d modelle/sherpa-onnx-whisper-base ] || curl -sSfL $R/asr-models/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C modelle
N=sherpa-onnx-supertonic-3-tts-int8-2026-05-11; [ -d modelle/$N ] || curl -sSfL $R/tts-models/$N.tar.bz2 | tar xj -C modelle
echo fertig
