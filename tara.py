import os 

def same_file(file1,file2):
    try:
        with open(file1, 'rb') as f1, open(file2, 'rb') as f2:
            return f1.read() == f2.read()
    except:
        return False

while True:
    data=input("Enter the file name: ")
    found_files=[]

    for root, dirs, files in os.walk("/", topdown=True):
        for file in files:
            if file==data:
                path=os.path.join(root,file)
                print(f"File found at: {path}")
                found_files.append(path)
            
    for i in range(len(found_files)):
        for j in range(i+1, len(found_files)):
            file1=found_files[i]
            file2=found_files[j]
            
            if same_file(file1, file2):
                print(f"\nDuplicate files found: \n{file1} and {file2}")
            
            ask=input("Do you want to delete one of the duplicate files? (yes/no): ").lower()
            if ask== "yes":
                os.remove(file2)
                print(f"{file2} has been deleted.")
        else:
            confirm=input("Do you want to delete this file? (yes/no): ").lower()
            if confirm == "yes":
                os.remove(path)
                print(f"{path} has been deleted.") 