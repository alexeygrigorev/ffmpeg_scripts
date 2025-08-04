import argparse
import subprocess
from pathlib import Path

# Constants
DEFAULT_TARGET_LUFS = -16
DEFAULT_OUTPUT_FILE = "merged_output.m4a"
AUDIO_FORMAT = "m4a"

def normalize_audio(input_path: Path, output_path: Path, target_lufs: int):
    cmd = [
        "ffmpeg",
        "-i", str(input_path),
        "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11",
        "-ar", "44100",
        "-y",
        str(output_path)
    ]
    subprocess.run(cmd, check=True)

def merge_audio_files(file_list, output_path: Path):
    list_file = output_path.parent / "concat_list.txt"
    with open(list_file, "w") as f:
        for file in file_list:
            f.write(f"file '{file.as_posix()}'\n")

    cmd = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", str(list_file),
        "-c", "copy",
        "-y",
        str(output_path)
    ]
    subprocess.run(cmd, check=True)
    list_file.unlink()

def process_folder(folder: Path, target_lufs: int, output_filename: str):
    all_files = sorted(folder.glob(f"*.{AUDIO_FORMAT}"))

    normalized_files = []
    for file in all_files:
        if "_normalized" in file.stem or file.name == output_filename:
            continue  # Skip already normalized or output file

        normalized_path = file.with_name(f"{file.stem}_normalized.{file.suffix}")
        print(f"Normalizing {file.name} → {normalized_path.name}")
        normalize_audio(file, normalized_path, target_lufs)
        normalized_files.append(normalized_path)

    # Collect all normalized files for merging
    normalized_files = sorted(folder.glob(f"*{AUDIO_FORMAT}"))
    normalized_files = [f for f in normalized_files if "_normalized" in f.stem]

    if not normalized_files:
        print("No normalized files found to merge.")
        return

    output_path = folder / output_filename
    print(f"Merging into {output_path.name}...")
    merge_audio_files(normalized_files, output_path)
    print(f"Done! Merged file saved at: {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Normalize and merge .m4a audio files.")
    parser.add_argument("folder", help="Path to folder containing .m4a files")
    parser.add_argument("--lufs", type=int, default=DEFAULT_TARGET_LUFS, help="Target LUFS (default: -16)")
    parser.add_argument("--output", default=DEFAULT_OUTPUT_FILE, help="Merged output file name")

    args = parser.parse_args()

    folder_path = Path(args.folder)
    if not folder_path.is_dir():
        print(f"Error: '{folder_path}' is not a directory.")
        return

    process_folder(folder_path, args.lufs, args.output)

if __name__ == "__main__":
    main()
