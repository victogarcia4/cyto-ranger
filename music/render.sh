#!/bin/bash
# Needs: fluidsynth, ffmpeg and the MuseScore_General soundfont (MIT). Writes one loop plus 3 s for a seamless join.
set -e; SF=${SF:-/usr/share/sounds/sf3/MuseScore_General_Full.sf3}
one(){ fluidsynth -ni -q -g ${G:-0.2} -r 44100 -o synth.polyphony=512 -o synth.reverb.active=1 -o synth.reverb.room-size=0.82 -o synth.reverb.damp=0.25 -o synth.reverb.width=1 -o synth.reverb.level=0.75 -o synth.chorus.active=0 -F $1.wav $SF $1.mid >/dev/null 2>&1
 ffmpeg -y -loglevel error -i $1.wav -t $2 -af "highpass=f=32,equalizer=f=110:t=q:w=1:g=2,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=1.5,highshelf=f=8000:g=2.5,acompressor=threshold=-24dB:ratio=1.6:attack=30:release=300,volume=${V:-6}dB,alimiter=limit=0.84:attack=4:release=80:level=false" -ac 2 $1.m.wav
 ffmpeg -y -loglevel error -i $1.m.wav -c:a libmp3lame -b:a 96k $1.mp3; }
one title 63.0 & one battle 56.334 & one clear 5.0 & wait
