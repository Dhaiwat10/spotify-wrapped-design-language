#!/bin/zsh
# Video -> every frame -> per-frame metrics -> contact sheets holding every frame.
# usage: ./run.sh <video> <work_dir> [points_scale]     (points_scale: 3 for an @3x phone recording, 2 for @2x, 1 for desktop)
set -e
V="$1"; W="${2:-./work}"; SC="${3:-3}"; HERE="${0:A:h}"
PY="${DS_PY:-python3}"     # needs: numpy, opencv-python-headless
mkdir -p "$W/frames" "$W/full" "$W/dense" "$W/overview" "$W/scenes" "$W/tmp"
read VW VH <<<"$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=' ' "$V")"
PW=$(( VW / SC )); PH=$(( VH / SC ))
# 1. timestamps of every frame
ffprobe -v error -select_streams v:0 -show_entries packet=pts_time -of csv=p=0 "$V" | sort -n > "$W/pts.txt"
# 2. every frame, twice: point-size (fast to scan) and full-res (to measure)
ffmpeg -v error -i "$V" -fps_mode passthrough -vf "scale=$PW:$PH:flags=area" -q:v 3 -start_number 0 "$W/frames/f_%05d.jpg"
ffmpeg -v error -i "$V" -fps_mode passthrough -q:v 2 -start_number 0 "$W/full/f_%05d.jpg"
N=$(ls "$W/frames" | wc -l | tr -d ' ')
# 3. per-frame motion + palette numbers for every frame
"$PY" "$HERE/metrics.py" "$W/frames" "$W/metrics.json"
# 4. overview (1 frame/second) and dense sheets (every frame, 60 per sheet)
"$PY" "$HERE/sheet.py" "$W/frames" "$W/overview/ov" 0 $((N-1)) 60 10 4 190
"$PY" "$HERE/sheet.py" "$W/frames" "$W/dense/s" 0 $((N-1)) 1 12 5 160
echo "frames: $N  ($PW x $PH pt @${SC}x).  Next: read overview/, split into segments, hand each segment + BRIEF.md to a reviewer."
