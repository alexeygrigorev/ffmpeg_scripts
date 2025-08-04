import os
import sys


files = sys.argv[1:]
print(files)


for file in files:
    name, ext = file.rsplit('.', maxsplit=1)
    new_name = f'{name}-out.{ext}'

    cmd = [
        'ffmpeg',
        '-i',
        file,
        '-force_key_frames',
        'source',
        '-x264-params',
        'keyint=20:scenecut=0',
        '-acodec',
        'copy',
        new_name
    ]

    print('executing', ' '.join(cmd))
    os.system(' '.join(cmd))