import os
from pathlib import Path

cur_path = Path.cwd()
filePath = cur_path / "Activity_09"
if not os.path.isdir(filePath):
    os.makedirs(filePath)
docPath = filePath / "Activity_09_Explanation.doc"
explanation = """
Activity 08 Explanation:

This Python program creates a folder named Activity_08 and generates 26 text files inside it.
Each text file is named A.txt, B.txt, ..., Z.txt, and contains the letters of its filename.
The program utilizes the pathlib and os modules to manage file paths and create directories.
Additionally, it uses shelve to store and retrieve the content of the text files.

Here's how it works:
ord('A') gets the ASCII value of the character 'A', which is 65.
chr(65 + i) converts the ASCII value back to a character. For i = 0, it becomes 'A', for i = 1, it becomes 'B', and so on.
Finally, appending ".txt" creates the file name with the desired format, such as "A.txt", "B.txt", etc.
"""
with open(docPath, "w") as doc_file:
    doc_file.write(explanation)
print("Activity_09 folder and .doc file created successfully.")
