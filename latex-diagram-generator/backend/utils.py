import os

def cleanup_temp_files():
    for ext in [".aux", ".log", ".tex"]:
        try:
            os.remove(f"output{ext}")
        except FileNotFoundError:
            continue