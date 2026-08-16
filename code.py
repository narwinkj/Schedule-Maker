import csv, pandas
print("Welcome to the schedule planner..!!")
print("Let us plan your schedule for the rest of the week.")
while True:
    day=input("Enter the today's day : ")
    if day.lower().strip()=='sunday':
        day_num=0
        break
    elif day.lower().strip()=='monday':
        day_num=1
        break
    elif day.lower().strip()=='tuesday':
        day_num=2
        break
    elif day.lower().strip()=='wednesday':
        day_num=3
        break
    elif day.lower().strip()=='thursday':
        day_num=4
        break
    elif day.lower().strip()=='friday':
        day_num=5
        break
    elif day.lower().strip()=='saturday':
        day_num=6
        break
    else:
        print("Enter a valid weekday.")
dictionary={0:'Sunday',1:'Monday',2:'Tuesday',3:'Wednesday',4:'Thursday',5:'Friday',6:'Saturday'}
print("You're at {} of this week.".format(dictionary[day_num].title()))
file_object=open('Schedule.csv','w+')
writer_object=csv.writer(file_object)
writer_object.writerow(['Day','6:00-7:00','8:00-9:00','9:00-12:00','12:00-13:00','13:00-17:00','17:00-18:00','18:00-20:00','20:00-23:00'])
if input('Whether you want to include today or not.? (Enter "yes" if yes.)').lower().strip()=='yes':
    for day_n in range(day_num,7):
        print("You're at {} of this week.".format(dictionary[day_n].title()))
        writer_object.writerow([dictionary[day_n],'Wake up and get freshed up','Breakfast','Class','Lunch','Class',input('What do you wanna do between 17:00-18:00..?'),'Dinner',input('What do you wanna do between 20:00-23:00..?')])
else:
    if day_num==6:
        print("There is no day left in the week.")
    for day_n in range(day_num+1,7):
        print("You're at {} of this week.".format(dictionary[day_n].title()))
        writer_object.writerow([dictionary[day_n],'Wake up and get freshed up','Breakfast','Class','Lunch','Class',input('What do you wanna do between 17:00-18:00..?'),'Dinner',input('What do you wanna do between 20:00-23:00..?')])
file_object.close()
file_object=open('Schedule.csv','r')
data_csv=csv.reader(file_object)
print('\n\n\n\nOUTPUT VIA CSV')
for row in data_csv:
    print(row)
print('\n\n\n\nOUTPUT VIA PANDAS')
data_pandas=pandas.read_csv('Schedule.csv')
print(data_pandas)
file_object.close()
