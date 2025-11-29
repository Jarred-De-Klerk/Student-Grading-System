Dictionary = {'Alice':[50,70,10],'Jarred':[95,45,62],'Ivan':[20,80,18]}

from statistics import *
Continue = True
while Continue == True:
    Menu = True
    print('Please log-in first before continuing.')

    Username = input('Username: ')
    Password = input('Password: ')

    BoolUser = Username.isalnum() #Makes it False or True depending if it is a letter/digit or not(#,^,etc.)
    if BoolUser != True:
        print('The username,',Username,'is invalid! Please do not make use of special characters!')        
    else:
        while Menu == True:
            print('Welcome,',Username+'!')
            print('Welcome to Grading Central!'+'\n')
            print('1','-','Enter Grades')
            print('2','-','Remove Student')
            print('3','-','Calculate Average Student\'s grade')
            print('4','-','Return to Log-in Screen'+'\n')

            Option = input('Please type in the number for what you would like to do today: ')

            if int(Option) == 1: #COMPLETE! Well DONE!!! HOORAY!
                Student = input('For which student would you like to enter their grades?: ')
                Grade = input('Their grade: ') 
                Dictionary[Student].append(int(Grade)) 
                print('Adding grade to',Student+'...')
                print(Dictionary) 

            elif int(Option) == 2:
                DelStudent = input('Which student do you want to remove?: ') 
                Confirmation = input('Are you sure you want to remove '+DelStudent+' from the class?: ') 
                if Confirmation == 'yes' or 'true':
                    del Dictionary[DelStudent]  
                    print(Dictionary)
                else:
                    Menu = False #To return back to what the user wants to do                    

            elif int(Option) == 3:
                CalcStudent = input('For which student do you want to calculate the average?: ')
                print('Calculating average for',CalcStudent+'...') 
                CalcAvg = mean(Dictionary[CalcStudent]) 
                print(CalcAvg)

            elif int(Option) == 4: #Puts the user back in the log-in screen
                print('Logging out...')
                Menu = False
                
#Ideas to later add: View grade form only a specific student.
#Redirecting to the menu (Selection of options)
#Play around and add some extra options in the MENU.