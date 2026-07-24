import os
import time
import schedule


def DeleteEmptyFile(dirname):

    try:
        for FolderName,SubFolderName,FileName in os.walk(dirname):

            for file in FileName:

                filepath=os.path.join(FolderName,file)

                try:

                      if(os.path.getsize(filepath)==0):
                        os.remove(filepath)

                        print(file,"deleted succesfully")

                        fobj=open("Log.txt","a")
                        fobj.write(filepath +"\n")
                        fobj.close()

                except PermissionError as pobj:
                        print("Permisiion denied:",file)


                except Exception:
                            print("Unable to delete:",file)


    except Exception :
            print("Inavlid Directery")

           


def main():

    dirname=input("Enter A Directery Name")


    if(not os.path.exists(dirname)):
        print("Directery Does Not Exits")
        return

    print("Automation Script Are Started.....")


    schedule.every(1).seconds.do(DeleteEmptyFile,dirname)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()



                














