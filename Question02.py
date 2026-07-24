import schedule
import time
import os
import datetime

def CheckFile():

    FileName="Demo.txt"

    fobj=open("FileSizelog.txt", "a")

    currrenttime=datetime.datetime.now()

    if(os.path.exists("Demo.txt")):

        size=os.path.getsize(FileName)

        fobj.write("File Size:"+str(size) +"bytes\n")
        fobj.write("Data Time:"+str(currrenttime)+"\n\n")

    else:
        fobj.write("File Not Found\n")
        fobj.write("Date Time:"+str(currrenttime)+"\n\n")


        fobj.close()




def main ():
    print("Application Started")
    CheckFile()

    schedule.every(1).seconds.do(CheckFile)

    while True:
        schedule.run_pending()
        time.sleep(1)



if __name__ == "__main__":
    main()