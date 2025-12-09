import os
from pathlib import Path

cur_path = Path.cwd()
filePath = cur_path / "Activity_07"
if not os.path.isdir(filePath):
    os.makedirs(filePath)
text = open(filePath/ 'personal_info.txt', 'w')
text.write('(Jonel Ramos' + ', 20' + ', Labo CN' + ', watching Kdrama)')
text.close()

text = open(filePath/ 'personal_info.txt', 'r')
print(text.read())
