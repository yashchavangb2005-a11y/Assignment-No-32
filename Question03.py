import  schedule
import time
import os

def Readfile():
    try:
        fobj=open("Demo.txt","r")

        data=fobj.read()

        if(data==""):
            print("File Is Empty")
        else:
            print("Contetes Of File Are")
            print(data)

            fobj.close()

    except FileExistsError as eobj:
        print("File Does Not Exit Error")

    except PermissionError as peobj:
        print("Permisiion Error")

    except FileNotFoundError as nobj:
        print("File Not Found Error")


        fobj.close()


def main():
    print("Automation Application Are Started")

    schedule.every(1).seconds.do(Readfile)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()