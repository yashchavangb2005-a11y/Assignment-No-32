import os
import shutil
import schedule
import time


def copyFile():

    source=input("Enter A Source Directory:")
    destination=input("Enter A Destination Directory:")

    if(not os.path.exists(source)):
        print("Source Does Not Exit")
        return

    if(not os.path.exists(destination)):
        print("Destination Does Not Exit")
        return

    file=os.listdir(source)


    for file in file:
        try:

            if(file.endswith(".txt")):

                source_file=os.path.join(source,file)
                destination_file=os.path.join(destination,file)

                shutil.copy(source_file,destination_file)

                print(file,"copied successfully ")

                fobj=open("Log.txt","a")
                fobj.write(file+"copied\n")
                fobj.close()

        except Exception as eobj:
            print("Unabale to copy:",file)


def main():
    print("Automation Script Are Started")

    schedule.every(1).seconds.do(copyFile)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()