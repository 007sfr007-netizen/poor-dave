#!/bin/bash
# kucult.sh in.mp4 : re-encodes in place so the file stays under 10 MB (upload limit of the Chrome tool)
set -e
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); R=$(python3 -c "print(int(min(4500,9.2*8*1024*1.024/$D-170)))")
ffmpeg -v error -y -i "$1" -c:v libx264 -preset slow -b:v ${R}k -maxrate $((R*3/2))k -bufsize $((R*2))k -pix_fmt yuv420p -pass 1 -passlogfile /tmp/kucult -an -f null /dev/null
ffmpeg -v error -y -i "$1" -c:v libx264 -preset slow -b:v ${R}k -maxrate $((R*3/2))k -bufsize $((R*2))k -pix_fmt yuv420p -pass 2 -passlogfile /tmp/kucult -c:a copy -movflags +faststart "$1.tmp.mp4"
mv "$1.tmp.mp4" "$1"; ls -l "$1"
