# ffmpeg_scripts

A collection of Python script wrappers for ffmpeg operations.

## Scripts Overview

### `audio_merge.py`
**Purpose**: Normalize and merge multiple .m4a audio files into a single output file.

**Features**:
- Normalizes audio files to a target LUFS level (default: -16)
- Merges all normalized files in alphabetical order
- Automatically skips already normalized files
- Supports custom output filename and LUFS target

**Usage**:
```bash
python audio_merge.py <folder_path> [--lufs <target_lufs>] [--output <filename>]
```

**Example**:
```bash
python audio_merge.py ./audio_folder --lufs -14 --output final_audio.m4a
```

---

### `cut-audio.py`
**Purpose**: Extract audio from a video file starting at a specific time point.

**Features**:
- Extracts 2 hours of audio starting from specified time
- Outputs audio in .m4a format
- Uses copy codec for fast processing

**Usage**:
```bash
python cut-audio.py <video_file> <start_time_in_seconds>
```

**Example**:
```bash
python cut-audio.py video.mp4 3600  # Extract audio starting at 1 hour
```

---

### `delta.py`
**Purpose**: Calculate time difference between two timestamps in HH:MM:SS format.

**Features**:
- Calculates the delta between two time strings
- Returns result in HH:MM:SS format
- Useful for determining duration between video/audio timestamps

**Usage**:
```bash
python delta.py <time1> <time2>
```

**Example**:
```bash
python delta.py 01:30:00 02:45:30  # Returns 01:15:30
```

---

### `recode.py`
**Purpose**: Re-encode video files with specific keyframe settings for better streaming.

**Features**:
- Forces keyframes at source scene changes
- Sets keyframe interval to 20 frames
- Disables scene cut detection
- Copies audio stream without re-encoding

**Usage**:
```bash
python recode.py <file1> [file2] [file3] ...
```

**Example**:
```bash
python recode.py video1.mp4 video2.mp4
```

---

### `replace-audio.py`
**Purpose**: Replace the audio track in a video file with a new audio file.

**Features**:
- Replaces original audio while keeping video unchanged
- Optional 60-second processing limit for testing
- Uses shortest input duration
- Preserves video quality with copy codec

**Usage**:
```bash
python replace-audio.py --file <video_file> --audio <audio_file> [--part]
```

**Example**:
```bash
python replace-audio.py --file video.mp4 --audio new_audio.m4a --part
```

---

### `volume.py`
**Purpose**: Adjust the volume of audio in video files.

**Features**:
- Increases/decreases audio volume by specified dB
- Optional 60-second processing limit for testing
- Preserves video quality with copy codec
- Supports both positive and negative volume adjustments

**Usage**:
```bash
python volume.py --file <video_file> --vol <volume_dB> [--part]
```

**Example**:
```bash
python volume.py --file video.mp4 --vol 5 --part  # Increase volume by 5dB for first 60 seconds
```

## Requirements

- Python 3.x
- ffmpeg (must be installed and available in PATH)
- Required Python packages:
  - `python-dateutil` (for `delta.py`)

## Installation

1. Ensure ffmpeg is installed on your system
2. Install required Python packages:
   ```bash
   pip install python-dateutil
   ```

## Notes

- All scripts use ffmpeg under the hood and require it to be properly installed
- Most scripts preserve video quality by using copy codecs where possible
- The `--part` flag in applicable scripts processes only the first 60 seconds for testing purposes
- Audio normalization in `audio_merge.py` uses EBU R128 loudness standards 
