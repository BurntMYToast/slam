("*******************************************************************")
import sys
from tkinter import Menu


print("\t\t\tSMARTPHONE DIRECTORY", flush=True)
print("*******************************************************************")
print("\tYou can now perform the following operation on this slambook\n")
print("1. Add new contact")
print("6. Exit")

def add_contant(pb):

    dip = []
    for i in range(len(pb[0])):
        if i == 0:
            dip.append(str(input("Enter Name: ")))
            if i == 1:
                dip.append(str(input("Enter Phone Number: ")))
                if i == 2:
                    dip.append(str(input("Enter Email ID: ")))
                    if i == 3:
                        dip.append(str(input("Enter Address: ")))
                        if i == 4:
                            dip.append(str(input("Enter Category(Family/Friend/Work/Others): ")))
                            pb.append(dip)
                            return pb
                        def thanks():
                            print("*******************************************************************")
                            print("Thank You for Using our slam Book")
                            print("Please Visit Again.")
                            print("*******************************************************************")
                            sys.exit("Goodbye, have a nice day!")

                            print(".........................................................")
                            print("Hello dear friends, welcome to the slam book")
                            print("You can proceed to explore the slam book and fill your details about your details about your friends")
                            print(".........................................................")

                            ch = 1
                            pb = initial_slam_book()
                            while ch in (1, 2, 3, 4, 5):
                                ch = Menu()
                                if ch == 1:
                                    pb = add_contant(pb)
                                else:
                                    thanks()