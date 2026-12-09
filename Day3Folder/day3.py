# Write all your codes for Day 3 here.
# COMMENT out the previous task before going on to the next task
print("hello from day3")

########################################################################
# Task 1:
#name = input ("what is your name :")
#title = input ("what is your title : ")
#commands = input ("what is your command : ")

#print (name + " " + title + " commands " + commands)


########################################################################
# Task 2:
#var1 = "60"
#var2= 20 
#print (var1 + str(var2))

#name = "Holly"     #string var
#num_pens = 10     #integer

#name = input ("Name : " )

#print (name + " bought" ,  str(num_pens) + " pens ")  



########################################################################
# Task 3:
#num_1 = input ("what is your 1st number : ")
#num_2 = input ("what is your 2nd number : ")


#print (num_1  + " + " + num_2 + " = " + str(int(num_1)+ int(num_2)))


########################################################################
# Task 4:
#item_buy = input ("what are you buying : ")
#num_units = input ("how many units of the item are u buying : ")
#item_price = 5 * int(num_units)

#print ("you are buying" + num_units + item_buy, "your total cost is " + str(item_price))



########################################################################
# Task 5:
#person_a = 40
#person_b = 21

#if person_a < person_b : 
   # print ("person b is so old hahahahahahaha")
#else : 
   # print ("person a is so old hahahahahahaha")


#person_height = input ("what is your height : ")

##print (" sorry you're to short to ride this ride")
#else : 
   # print ("Yay! your tall enough to ride the ride ")


########################################################################
# Task 6:
#real_password = "passme"

#user_input = input ("what is the passowrd ? ")

#if real_password == user_input :
    #print ("access granted")
#else : 
    #print ("access denied, are u a hacker")


########################################################################
# Task 7:
import random
for i in range (10) : 

    num = random.randint (1,100)

    print (num)



########################################################################
# Task 8:
import random  
num_1 = random.randint(1,100)
num_2 = random.randint (1,100)
student_input = input(str(num_1) + "+ " + str(num_2) + " = ")
sum = (num_1 + num_2 )
if int(student_input) == sum : 
    print (" answer correct")
else : 
    print ("go see the principal ")

########################################################################
# Additional exercises: