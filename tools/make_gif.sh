#!/usr/bin/env bash
# Make images/crush_cad_orbit.gif from the CAD walkthrough video (0:03-0:10).
#   tools/make_gif.sh path/to/20220102_223244.mp4
set -euo pipefail
V=${1:-$HOME/Downloads/past-projects/20220102_223244.mp4}
OUT="$(dirname "$0")/../images/crush_cad_orbit.gif"
ffmpeg -v error -y -ss 3 -to 10 -i "$V" -filter_complex \
  "hqdn3d=6:6:8:8,fps=10,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" \
  "$OUT"
echo "$OUT"
