#To record student data, then compute details. It also has data retention feature like other master project .py file using local storage system files with Python file handling!
x={0:"Physics",1:"Chemistry",2:"Maths",3:"English",4:"CS"};hi_mat=0;small_n=str()
def load_system_state():
    global d
    try:
        with open("saved_dict.txt","r") as f:
            d=f.read()
            if d=="":
                d=dict()
            else:
                d=eval(d)
    except FileNotFoundError:
        d={}
def save_system_state():
    with open("saved_dict.txt","w") as fob:
        fob.write(str(d))
def calculate_details():
    global hi_perc,class_avg,grade,rank_list,perc_list,tot_list
    grade={};rank_list=[];perc_list=list();tot_list=[]
    hi_perc=0
    for nm,details in d.items():
        tot=sum(details["Marks"])
        perc=tot/5
        tot_list.append(tot)
        perc_list.append(perc)#For ....!
        rank_list.append((nm,perc))#For further use!
        if perc>=hi_perc:
            hi_perc=perc
        grd=assign_grade(perc)
        if grd in grade:
            grade[grd]+=1
        else:
            grade[grd]=1
    try:
        class_avg=sum(perc_list)/len(perc_list)
    except ZeroDivisionError:
        class_avg=0
def take_data():
    N=int(input("Enter total number of students in your school:"))
    for i in range(1,N+1):
        print("\nEnter name of student",i,end=":(If any name is same as another student then enter with altered case characters.)\n")
        nm=input()
        while 1:
            if not nm.isalpha():
                nm=input("Incorrect input!!! Enter name again:")
            else:
                break
        roll=int(input("Enter roll number:"))
        marks=[int(input("Enter Physics marks:")),int(input("Enter Chemistry marks:")),int(input("Enter Maths marks:")),int(input("Enter English marks:")),int(input("Enter CS marks:"))]
        for j in range(5):
            while 1:
                if marks[j]<0 or marks[j]>100:
                    print("Incorrect input!!! Enter",x[j],"marks again:")
                    marks[j]=int(input())
                else:
                    break
        att=float(input("Enter attendance %:"))
        while 1:
            if att<0 or att>100:
                att=float(input("Incorrect input!!! Enter attendance % again:"))
            else:
                break
        d.setdefault(nm,{"Roll":roll,"Attendance":att,"Marks":marks})
def display_all_reports():
    for nm,det in d.items():
        perc=sum(det["Marks"])/5
        print("\n\n***Result for",nm+":***")
        print("Total marks obtained- ",sum(det["Marks"]),"/500",sep="")
        print("Percentage-",perc,end="%\n")
        print("Grade-",assign_grade(perc))
        at=det["Attendance"]
        if at<75.0:
            print("Not Eligible.")
            continue
        for i in det["Marks"]:
            if i<33:
                print("Needs Improvement.")
                break
        else:
            print("Promoted.")
def assign_grade(perc):
    if perc>=90:
        grd="A1"
    elif perc>=80:
        grd="A2"
    elif perc>=70:
        grd="B1"
    elif perc>=60:
        grd="B2"
    elif perc>=50:
        grd="C"
    else:
        grd="Fail"
    return grd
def topper_finder():
    t=list()
    names=()#tuple()
    for nm,details in d.items():
        perc=sum(details["Marks"])/5
        if perc==hi_perc:
            t.append((nm,details["Marks"][2]))
    if len(t)==1:
        print("\nTopper- ",t[0][0])
    else:
        l=[mat for n,mat in t]
        hi_mat=max(l)
        for n,mat in t:
            if hi_mat==mat:
                names+=(n,)
        if len(names)==1:
            print("\nTopper- ",names[0])
        else:
            small_n=names[0]
            for name in names[1:]:
                if small_n>name:
                    small_n=name
            print("\nTopper- ",small_n)
def sort_desc(l):
    for j in range(len(l)-1):
        for i in range(1,len(l)):
            if l[i]>l[i-1]:
                x=l[i-1]
                l[i-1]=l[i]
                l[i]=x
    return l
def ranklist():
    sorted_perc=sort_desc(perc_list)
    print("Rank list:")
    c=1
    for perc in sorted_perc:
        for nm,per in rank_list:
            if per==perc:
                print(c,".",nm+"-",perc,sep="")
                c+=1
                break
def recursive_count():
    counter=0
    for perc in perc_list:
        if perc>class_avg:
            counter+=1
    print("No.of students scoring above class average- ",counter)
def vowel_palin():
    for name in d:
        v=0
        print("For",name+":")
        for char in name:
            if char in "AEIOUaeiou":
                v+=1
        print("Vowels in name- ",v)
        reverse_name=name[::-1]
        if reverse_name.lower()==name.lower():
            print("Name is palindrome!")
        else:
            print("Name is not palindrome!")
def pattern_generator():
    print("Grade-wise star pattern:")
    for data in grade:
        print(data,end="- ")
        for i in range(grade[data]):
            print("*",end=str())
        print()
def search():
    ch=int(input("Enter 1 to search using roll and 2 to use name:"));r=0;n=""
    if ch==1:
        r=int(input("Enter roll:"))
    elif ch==2:
        n=input("Enter name:")
    else:
        print("Invalid input. Call function again!")
        return None
    for nm,det in d.items():
        if (nm.upper()==n.upper() and r==0) or (det["Roll"]==r and n==""):
            perc=sum(det["Marks"])/5
            print("Student found- ",nm)
            print("Result for ",nm,":",sep=str())
            print("Total marks obtained- ",sum(det["Marks"]),"/500",sep="")
            print("Percentage-",perc,end="%\n")
            print("Grade-",assign_grade(perc))
            at=det["Attendance"]
            if at<75.0:
                print("Not Eligible.")
                continue
            for i in det["Marks"]:
                if i<33:
                    print("Needs Improvement.")
                    break
            else:
                print("Promoted.")
def show_stats():
    print("Class average-",class_avg)
    recursive_count()
    sum_dev=0;phy=0;chem=0;mat=0;eng=0;CS=0;fail_dic={"Physics":0,"Chemistry":0,"Mathematics":0,"English":0,"CS":0}
    for perc in perc_list:
        dev=class_avg-perc
        sum_dev+=(dev**2)
    sum_avg=sum_dev/len(perc_list)
    stan_dev=sum_avg**(0.5)
    for details in d.values():
        marks=details["Marks"]
        phy+=marks[0]
        chem+=marks[1]
        mat+=marks[2]
        eng+=marks[3]
        CS+=marks[4]
        if marks[0]<33:
            fail_dic["Physics"]+=1
        if marks[1]<33:
            fail_dic["Chemistry"]+=1
        if marks[2]<33:
            fail_dic["Mathematics"]+=1
        if marks[3]<33:
            fail_dic["English"]+=1
        if marks[4]<33:
            fail_dic["CS"]+=1
    n=len(d)
    subject_avg=[phy/n,chem/n,mat/n,eng/n,CS/n]
    index=subject_avg.index(max(subject_avg))
    subject=x[index]
    print("Highest subject average- ",max(subject_avg),"(",subject,")",sep="")
    fail_list=[x for x in fail_dic.values()]
    max_fail=max(fail_list)
    max_failed_subjects=list()
    for sub,fails in fail_dic.items():
        if fails==max_fail:
            max_failed_subjects.append(sub)
    print("Subjects with maximum failure:")
    for sub in max_failed_subjects:
        print(sub)
load_system_state()
calculate_details()
#No try-except use here for this whole while menu display block below so all runtime errors will displayed in technical way instead of user-friendly like in master question py file!
while True:
    print("\t\t\t-----MENU-----")
    print("1. Add student data\n2. Display all students\n3. Show Topper\n4. Show Rank List\n5. Search Student\n6. Show Statistics\n7. Extra details\n8. Exit")
    ch=int(input("Enter your choice:"))
    if ch==1:
        take_data()
        save_system_state()
        load_system_state()
        calculate_details()
    elif ch==2:
        display_all_reports()
    elif ch==3:
        topper_finder()
    elif ch==4:
        ranklist()
    elif ch==5:
        search()
    elif ch==6:
        show_stats()
    elif ch==7:
        vowel_palin()
        pattern_generator()
    elif ch==8:
        print("Thanks for using this system! Click run again to execute the backend logic system")
        save_system_state()
        break
    else:
        print("Invalid input!")