import schedule
import time
import os
import datetime

def CraeteFile():

    currenttime=datetime.datetime.now()

    Filename= "File_"+ currenttime("%d_%m_%Y_%H_%M_%S") + ".txt"

    fobj=open(Filename,"w")

    fobj.write("FileName:" +Filename +"\n")
    fobj.write("Creation Date:",+"\n")
    currenttime.strftime("%d_%_m_%Y") +"\n"
    fobj.write("Creation Time :" + currenttime.strftime("%H:%M:%S")+ "\n")

    fobj.close()


def main ():

        print("Automation Application Started + \n")
        schedule.every(1).minutes.do(CraeteFile)


        while True:
            schedule.run_pending()
            time.sleep()



if __name__ == "__main__":
    main()