#!/bin/bash
# Installs the voices and libraries. About one minute on a fresh machine.
set -e
pip install -q --break-system-packages cairocffi soundfile kokoro-onnx piper-tts opencv-python-headless numpy 2>&1 | grep -iv warning || true
D=${DAVE_MODELS:-$HOME/dave_models}; mkdir -p $D; cd $D
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s k.onnx ] || curl -sSLf -o k.onnx $K/kokoro-v1.0.onnx
[ -s v.bin ] || curl -sSLf -o v.bin $K/voices-v1.0.bin
for v in fahrettin fettah; do [ -d $v ] || { curl -sSLf -o $v.tbz https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-tr_TR-$v-medium.tar.bz2; mkdir $v; tar xjf $v.tbz -C $v --strip-components=1 --no-same-owner; rm $v.tbz; }; done
fc-list | grep -q "Comic Relief" || echo "MISSING FONT: Comic Relief (Google Fonts, OFL). Install it before drawing."
echo ready
