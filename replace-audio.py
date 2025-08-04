import os
import argparse

parser = argparse.ArgumentParser(description='Replace audio in a video file.')
parser.add_argument('--file', help='Original video file')
parser.add_argument('--audio', help='New audio file to replace the original audio')
parser.add_argument('--part', action='store_true', help='Process only the first 60 seconds')

args = parser.parse_args()

video_file = args.file
audio_file = args.audio
part = args.part

print(f'Replacing audio in {video_file} with {audio_file} (part={part})')

name, ext = video_file.rsplit('.', maxsplit=1)
new_name = f'{name}-new-audio.{ext}'

cmd = [
    'ffmpeg',
    '-i', video_file,
    '-i', audio_file,
    '-c:v', 'copy',  # Copy the video stream as is
    '-map', '0:v:0',  # Use the video stream from the first input file
    '-map', '1:a:0',  # Use the audio stream from the second input file
    '-shortest'  # Finish encoding when the shortest input stream ends
]

if part:
    cmd.extend(['-t', '60'])

cmd.append(new_name)

cmd_str = ' '.join(cmd)
print('Executing:', cmd_str)
os.system(cmd_str)
