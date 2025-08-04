
import sys
import os

def extract_sound(video_in, audio_out, from_sec):
    # 7200 is 2 hours in seconds
    command = f"ffmpeg -ss {from_sec} -t 7200 -i {video_in} -vn -acodec copy {audio_out}"
    #command = f"ffmpeg -ss {from_sec} -t 7200 -i {video_in} -q:a 0 -map a {audio_out}"
    print(command)
    os.system(command)


video_in = sys.argv[1]
audio_out = video_in.split('.')[0] + '.m4a'

from_sec = sys.argv[2]

print('input:', video_in)
print('output:', audio_out)

extract_sound(video_in, audio_out, from_sec)
