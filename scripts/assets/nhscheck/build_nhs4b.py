"""6.43 (B5): Check your NHS login, step 4, with "Yes, trust this device" as in How to sign in.
The first video (g-nhs-4) showed "Not now" being tapped. This one is made from two videos already in clips/ (so it needs
no recording and holds only the made-up details):
  - How to sign in's step 4 (g-sign2-4) from 16.2 s: the Trust this device page, Yes is tapped, then Continue;
  - the old g-nhs-4 from 4.6 s: Checking your details, then the Your NHS account page.
The two meet on "Checking your details" with a 0.3 s cross-fade.
usage: python3 scripts/assets/nhscheck/build_nhs4b.py   (writes clips/g-nhs-4b.mp4 and .jpg, prints the length)"""
import subprocess
from pathlib import Path
CL = Path(__file__).resolve().parents[3] / 'clips'
A0, AD, B0, XF = 16.2, 5.3, 4.6, 0.3
out = CL / 'g-nhs-4b.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(A0), '-t', str(AD), '-i', str(CL / 'g-sign2-4.mp4'), '-ss', str(B0), '-i', str(CL / 'g-nhs-4.mp4'),
                '-filter_complex', f'[0:v]fps=30,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration={XF}:offset={AD - XF}[v]',
                '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60',
                '-movflags', '+faststart', str(out)], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-frames:v', '1', '-q:v', '3', str(CL / 'g-nhs-4b.jpg')], check=True)
d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(out)], capture_output=True, text=True).stdout.strip()
print('g-nhs-4b', d, 's', out.stat().st_size, 'bytes')
