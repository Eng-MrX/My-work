Hospital_patients=[]
def Add_patient():
    new_patient=input("Enter the patient full name: ").lower()
    while True:
        gender=input("What is the gender: ").lower()
        if gender=="male":
            condition_male=input("What is his condition: ")
            break
        elif gender=="female":
            condition_female=input("What is her condition: ")
            break
        else:
            print("There are only females and males")
    while True:
        try:
            age=int(input("age: "))
            break
        except:
            ValueError
            print("Age doesn't have letters or symbols try again")
    Hospital_patients.append(new_patient)
    print(new_patient,"Has been added as a patient")
def discharge_patients():
    discharged_patient=input("Enter the patient full name: ").lower()
    if discharged_patient not in Hospital_patients:
        print("There is no patient here named",discharged_patient)
    else:
        Hospital_patients.remove(discharged_patient)
        print(discharged_patient,"Has been discharged")
def view_patients():
    if Hospital_patients==[]:
        print("There are no patients here")
    else:
        count=0
        for i in Hospital_patients:
            count+=1
            print(count,".",i,sep="")
while True:
    print("\n"*3)
    print("Welcome to our hospital")
    print("How can I help you today")
    while True:
        try:
            decision=int(input("1.Add a patient\n2.Discharge patient\n3.View patients\n4.Exit\nYour answer: "))
            break
        except:
            ValueError
            print("Enter only numbers")
    if decision==1:
        Add_patient()
    elif decision==2:
        discharge_patients()
    elif decision==3:
        view_patients()
    elif decision==4:
        print("Thank you for coming\nBye bye")
        break