#!/usr/bin/env python3
"""Two-pass linear loudnorm: python3 scripts/master_audio.py build/mix.wav build/master.wav  (target -14 LUFS, TP -2.0 like ref -2.4)"""
import subprocess, sys, json, re
src, dst = sys.argv[1], sys.argv[2]
r = subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af','loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m = json.loads(r[r.rfind('{'):r.rfind('}')+1])
af = f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-af',af,'-ar','48000',dst],check=True)
r = subprocess.run(['ffmpeg','-hide_banner','-i',dst,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=r[r.rfind('Summary'):]
print('mastered LUFS',re.findall(r'I:\s+(-?[\d.]+) LUFS',s),'TP',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',s))
