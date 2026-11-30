#!/bin/bash
# WissenKlick-Pipeline wiederherstellen (nach neuem Container). Aus dem Repo-Root ausführen: bash wissenklick_pipeline/restore.sh
set -e; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/user/wissenklick/weekly /home/user/wissenklick/assets /home/user/wissenklick/longform2/wb /home/user/laender/wb /home/user/roulette/vo /home/user/artemnovitckii/claude-animation-skills/skills/geldstapel/assets/sfx
cp -rn "$P"/weekly/. /home/user/wissenklick/weekly/
cp -n "$P"/laender_wb/* /home/user/laender/wb/
cp -n "$P"/wissenklick/theme.py /home/user/wissenklick/; cp -n "$P"/wissenklick/logo_sq.jpg /home/user/wissenklick/assets/
cp -n "$P"/longform2/{longform_mc.js,head16.html,tail16.html,build_chunks.py} /home/user/wissenklick/longform2/wb/; cp -n "$P"/longform2/{mc_data.py,make_spec.py,assemble.py,pops_mc.py} /home/user/wissenklick/longform2/
cp -n "$P"/sfx/*.wav /home/user/artemnovitckii/claude-animation-skills/skills/geldstapel/assets/sfx/
cp -n "$P"/asr/asr.py /home/user/roulette/vo/
echo "OK. Fehlt noch: Musik /home/user/el_in/cinematic_promo.mp3 (neu hochladen) und das Whisper-Modell (sherpa-onnx-whisper-small, Pfad in asr.py)."
