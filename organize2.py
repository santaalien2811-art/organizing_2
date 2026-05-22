
import os
import shutil

path = "E:/organize 2"

files = os.listdir(path)

for file in files:

    if file.endswith(".txt"):

        document_path = path + "/Documents"

        if not os.path.exists(document_path):
            os.makedirs(document_path)

        shutil.move(path + "/" + file,
                    document_path + "/" + file)
        
    elif file.endswith(".bmp"):

        bmp_path = path + "/Image"

        if not os.path.exists(bmp_path):
            os.makedirs(bmp_path)

        shutil.move(path + "/" + file,
                    bmp_path + "/" + file)
        
    elif file.endswith(".mp4"):

        mp4_path = path + "/Videos"

        if not os.path.exists(mp4_path):
            os.makedirs(mp4_path)

        shutil.move(path + "/" + file,
                    mp4_path + "/" + file)
        

    elif file.endswith(".rar"):

        rar_path = path + "/Winrar"

        if not os.path.exists(rar_path):
            os.makedirs(rar_path)

        shutil.move(path + "/" + file,
                    rar_path + "/" + file)   
        
    elif file.endswith(".zip"):

        zip_path = path + "/archives"

        if not os.path.exists(zip_path):
            os.makedirs(zip_path)

        shutil.move(path + "/" + file,
                    zip_path + "/" + file)    
        
    elif file.endswith(".py"):

        py_path = path + "/python"

        if not os.path.exists(py_path):
            os.makedirs(py_path)

        shutil.move(path + "/" + file,
                    py_path + "/" + file)

        print(f"Moved {file}")    






        print(f"Moved {file}")

