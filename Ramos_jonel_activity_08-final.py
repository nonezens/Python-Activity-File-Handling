from pathlib import Path
import os

currentPath = Path.cwd()
folder = currentPath / 'Activity_08'
if not os.path.isdir(folder):
    os.makedirs(folder)
for i in range(26):
    fileName = chr(ord('A') + i) + ".txt"

    filePath = folder / fileName

    with open(filePath, 'w') as text:
        text.write(fileName[:-4])
print("Activity_08 folder and text files created successfully.")
