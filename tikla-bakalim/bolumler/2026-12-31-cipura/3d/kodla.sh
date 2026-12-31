#!/bin/bash
ffmpeg -loglevel error -y -framerate 30 -i fr/f_%05d.jpg -i mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ../cikti/$1
