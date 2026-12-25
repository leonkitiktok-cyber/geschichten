#!/bin/bash
# ./bauen.sh <ordner> stimme|vorschau|video
set -e; ROOT="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$ROOT/videos"; cd "$ROOT/geschichten/$1"; G="$ROOT/engine"
case $2 in
 stimme) python3 -W ignore $G/narr.py 2>&1 | grep -vE "sandbox|Missing";;
 vorschau) rm -f st*.jpg; python3 -W ignore $G/render.py still; ls st*.jpg;;
 video) python3 -W ignore $G/audio2.py; rm -f seg*.mp4
  python3 -W ignore $G/render.py go 0 & a=$!; python3 -W ignore $G/render.py go 1; wait $a
  ls seg??.mp4 | sed "s/^/file /" > l.txt
  ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -vf hqdn3d=1.5:1.5:3:3 -c:v libx264 -preset veryfast -crf 24 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$ROOT/videos/$1.mp4"
  rm -f seg*.mp4; ffprobe -v error -show_entries format=duration,size -of compact "$ROOT/videos/$1.mp4";;
esac
