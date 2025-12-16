import subprocess
import os

DOWNLOADS_DIR = os.path.join(os.path.expanduser("~"), "Downloads")

OUTPUT_DIR = os.path.join(DOWNLOADS_DIR, "stems")

def separate_audio(file_path: str):
    if not os.path.exists(file_path):
        raise Exception("Arquivo não encontrado")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    command = [
        "demucs",
        file_path,
        "-o",
        OUTPUT_DIR
    ]

    subprocess.run(command, check=True)

    song_name = os.path.splitext(os.path.basename(file_path))[0]
    song_dir = os.path.join(OUTPUT_DIR, "htdemucs", song_name)

    stems = os.listdir(song_dir)

    return {
        "output_dir": song_dir,
        "stems": stems
    }
