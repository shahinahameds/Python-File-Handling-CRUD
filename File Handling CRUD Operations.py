#Project of CRUD operations on file


from pathlib import Path
import os
#os will not be used much but for deleting path it can be



def createfile():
#using try block to avoid exceptions    
    try:    
        name=input("Enter name of file:")
        path=Path(name)
    #To create a path for the new file 

        if not path.exists():
    #using if and else so that if path already exist we will get error, so to avoid we are using not path.exists        
            with open(path,"w") as fs:
    #w mode bcz we cant write with x mode         
                data=input("Enter what u want to write: ")
                fs.write(data)
            print("File created successfully") 

        else:
            print("File name already exists")       


    except Exception as err:
        print(f"An error occured as {err}")
    pass




def readfile():
    try:
        name=input("Enter name of file:")
        path=Path(name)
        if path.exists():
            with open(path,"r") as fs:
                data=fs.read()
                print(f"Your data is \n{data}")
        else:
            print("File does not exist")  
    except Exception as err:
        print(f"An error occured as {err}")              
    pass




def updatefile():

    try:

        name=input("Enter name of file:")
        path=Path(name)

        if path.exists():
            print("operations to be performed on file:")
            print("1. Renaming the file")
            print("2. Appending data to the file")
            print("3. Overwriting the file")
            choice=int(input("Enter your choice:"))


            if choice==1:
                newname=input("Enter new name of file:")
                new_path=Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("File renamed successfully")
                else:
                    print("File name already exists")    


            elif choice==2:
                with open(path,"a") as fs:
                    data=input("Enter what u want to append: ")
                    fs.write("\n"+data)
    #\n is used to append data in new line
                print("Data appended successfully")
            elif choice==3:
                with open(path,"w") as fs:
                    data=input("Enter the data to overwrite")
                    fs.write(data)
                print("File overwritten successfully")        



        else:
            print("File does not exist")


    except Exception as err:
        print(f"An error occured as {err}")                    



    pass




def deletefile():

    try:

        name=input("Enter name of file:")
        path=Path(name)
        if path.exists():
            os.remove(path)
            print("File deleted successfully")
            #or path.unlink() can also be used to delete file instead of os.remove(path) as we have imported path from pathlib module and os module
        else:
            print("File does not exist")    


    except Exception as err:
        print(f"An error occured as {err}")        



    pass


print("press 1 to create file:")
print("press 2 to read file:")
print("press 3 to update file:")
print("press 4 to delete file:")

a=int(input("Enter your choice:"))


if a==1:
    createfile()
if a==2:
    readfile()
if a==3:
    updatefile()
if a==4:
    deletefile()        


