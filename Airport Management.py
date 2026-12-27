import mysql.connector as Proj
obj=Proj.connect(host="localhost",user="root",passwd="Jiku792005",database="AIRPORT")
K=obj.cursor()
print("CHOOSE THE CITY OF DEPARTURE FROM THE FOLLOWING CITIES:-\n1.New Delhi\n2.Mumbai\n3.Bhubaneswar\n4.Bengaluru\n5.Chennai")
Departure=input("Enter the city of Departure:-")
L=["New Delhi","Mumbai","Bhubaneswar","Bengaluru","Chennai"]
if Departure not in L:
    print("The above written departure place is not listed in the departure list.\nKindly check its spelling.")
    Departure=input("Enter the city of Departure:-")
print("CHOOSE THE CITY OF TRAVEL FROM THE FOLLOWING CITIES:-\n1.New Delhi\n2.Mumbai\n3.Bhubaneswar\n4.Bengaluru\n5.Chennai")
Destination=input("Enter the city of Destination:-")
if Destination not in L:
    print("The above written destination is not listed in the destination list.\nKindly check its spelling.")
    Destination=input("Enter the city of destination:-")
if Destination==Departure:
    print("Please type the correct destination")
    Destination=input("Enter the city of destination:-")
Date=input("Enter the date of departure(DD/MM/YYYY):- ")
Datelist=Date.split("/")
d={'01':1,'02':2,'03':3,'04':4,'05':5,'06':6,'07':7,'08':8,'09':9,'10':10,'11':11,'12':12,'13':13,'14':14,'15':15,'16':16,'17':17,'18':18,'19':19,'20':20,'21':21,'22':22,'23':23,'24':24,'25':25,'26':26,'27':27,'28':28,'29':29,'30':30,'31':31}
day=d[Datelist[0]]
m={'01':1,'02':4,'03':4,'04':0,'05':2,'06':5,'07':0,'08':3,'09':6,'10':1,'11':4,'12':6}
month=m[Datelist[1]]
if Datelist[2]=='2023':
    x=23 
    y=5
    z=6
elif Datelist[2]=='2024':
    x=24
    y=5
    z=6
else:
    print('Flights for that date is not available')
name=(day+month+x+y+z)%7
Li=['SATURDAY','SUNDAY','MONDAY','TUESDAY','WEDNESDAY','THURSDAY','FRIDAY']
DAY=Li[name]
if Destination and Departure in L:
    n=int(input("Enter the number of passengers:-"))
    print("B=Business Class\nE=Economic Class")
    C=input("Enter the class:-")
    if C=='B' or C=='E':
        C=C
    else:
        print("Kindly enter the correct class")
        C=input("Enter the class:-")
    Name=[]
    Age=[]
    Gender=[]
    for i in range(0,n):
        i=i+1
        print("Information of passenger",i,sep="-")
        N=input("Enter the name:-") 
        A=int(input("Enter the age:-"))
        G=input("Enter the gender(M/F):-")
        Name.append(N)
        Age.append(A)
        Gender.append(G)
if Departure=='Bhubaneswar' and Destination=='New Delhi':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bhubaneswar' AND DESTINATION='New Delhi'"
elif Departure=='Bhubaneswar' and Destination=='Mumbai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bhubaneswar' AND DESTINATION='Mumbai'"
elif Departure=='Bhubaneswar' and Destination=='Bengaluru':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bhubaneswar' AND DESTINATION='Bengaluru'"
elif Departure=='Bhubaneswar' and Destination=='Chennai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bhubaneswar' AND DESTINATION='Chennai'"
elif Departure=='New Delhi' and Destination=='Bhubaneswar':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='New Delhi' AND DESTINATION='Bhubaneswar'"
elif Departure=='New Delhi' and Destination=='Mumbai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='New Delhi' AND DESTINATION='Mumbai'"
elif Departure=='New Delhi' and Destination=='Bengaluru':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='New Delhi' AND DESTINATION='Bengaluru'"
elif Departure=='New Delhi' and Destination=='Chennai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='New Delhi' AND DESTINATION='Chennai'"
elif Departure=='Mumbai' and Destination=='Bhubaneswar':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Mumbai' AND DESTINATION='Bhubaneswar'"
elif Departure=='Mumbai' and Destination=='New Delhi':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Mumbai' AND DESTINATION='New Delhi'"
elif Departure=='Mumbai' and Destination=='Bengaluru':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Mumbai' AND DESTINATION='Bengaluru'"
elif Departure=='Mumbai' and Destination=='Chennai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Mumbai' AND DESTINATION='Chennai'"
elif Departure=='Bengaluru' and Destination=='Bhubaneswar':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bengaluru' AND DESTINATION='Bhubaneswar'"
elif Departure=='Bengaluru' and Destination=='New Delhi':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bengaluru' AND DESTINATION='New Delhi'"    
elif Departure=='Bengaluru' and Destination=='Mumbai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bengaluru' AND DESTINATION='Mumbai'"
elif Departure=='Bengaluru' and Destination=='Chennai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Bengaluru' AND DESTINATION='Chennai'"
elif Departure=='Chennai' and Destination=='Bhubaneswar':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Chennai' AND DESTINATION='Bhubaneswar'"
elif Departure=='Chennai' and Destination=='New Delhi':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Chennai' AND DESTINATION='New Delhi'"
elif Departure=='Chennai' and Destination=='Mumbai':
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Chennai' AND DESTINATION='Mumbai'"
else:
    P="SELECT * FROM FLIGHT WHERE DEPARTURE='Chennai' AND DESTINATION='Bengaluru'"    
K.execute(P)
X=K.fetchone()
d2={'MONDAY':3,'TUESDAY':4,'WEDNESDAY':5,'THURSDAY':6,'FRIDAY':7,'SATURDAY':8,'SUNDAY':9}
XL=list(X)
Time=XL[d2[DAY]]
print(Time)
Price=XL[2]
if C=='B':
    Price=Price*1.1
    Price=Price//1
print("The price for your flight will be:-",Price)
print("Do you want to book the ticket?\n1.Yes\n2.No")
Choice=input("Enter your choice:-")
if Choice=='1':
    print("Ticket is booked.\nHave a nice journey.")
    for i in range(0,n):
        i=i+1
        print("--------------------X--------------------X--------------------X----------------------")
        print("TICKET of Passenger",i,":-",sep='-')
        print("NAME:",Name[i-1],"\n\nAGE:",Age[i-1],"                              GENDER:",Gender[i-1],"\n\nDEPARTURE:",Departure,"\n\nDESTINATION:",Destination,"\n\nDATE:",Date,"                     TIME:",Time,"\n\nCLASS:",C,"                             PRICE:",Price)
        if i==n:
            print("--------------------X--------------------X--------------------X----------------------")
            print("THANK YOU FOR USING OUR SYSTEM WE HOPE THAT YOU HAVE A SAFE AND SECURE FLIGHT")
else:
    print("THANK YOU FOR USING OUR SYSTEM WE HOPE TO COME IN YOUR SERVICE NEXT TIME")
obj.close()

        
        
    
        
    
