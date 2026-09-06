from pathlib import Path
def get_current_path():
    return Path.cwd()
print(get_current_path())