import os

import argparse

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('--vol', type=int)
parser.add_argument('--file')
parser.add_argument('--part', action='store_true')

args = parser.parse_args()

file = args.file
vol = args.vol
part = args.part

print(f'increasing volume for {file} by {vol}dB (part={part})')

name, ext = file.rsplit('.', maxsplit=1)
new_name = f'{name}-out.{ext}'

cmd = [
    'ffmpeg',
    '-i',
    file,
    '-filter:a',
    f"volume={vol}dB",
    '-vcodec',
    'copy'
]

if part:
    cmd.extend(['-t', '60'])

cmd.extend([new_name])

print('executing', ' '.join(cmd))
os.system(' '.join(cmd))