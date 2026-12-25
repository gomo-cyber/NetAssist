print("Welcome to NetAssistance")
print("Your personal network assistant")

print("What problem are you experiencing? ")

print(""" 
          1. No Internet connection
          2. Website not loading
          3. Slow internt
          4. Exit
""")


def no_internet_troubleshoot():
 answer = input("Are other devices connected to the internt: ").lower().strip()
 if answer == "yes":
      print("This might be an isolated device issue ")
 elif answer == "no":
       print("It could be a router,modem or ISP connectivity issue.")
 else:
     print("Invalid")

def website_troubleshoot():
 answer = input("Are other websites loading: ").lower().strip() 
 if answer == "yes":
    print("The specific website might be down ")
 elif answer == "no":
    print("There could be internet connectivity problems or DNS problems.")
 else:
    print("Invalid ")

def slow_internet_troubleshoot():
  answer = input("Are all devices experiencing slow internt: ").lower().strip()
  if answer == "yes":
      print("The issue could be router performance or ISP connection")
  elif answer == "no":
      print("The problem could be device performance or weak Wi-Fi signal.")
  else:
      print("Invalid")


       

while True:

 choice = input("Enter the choice: ")

 if choice == "1":
        print("1. No Internet connection ")
        no_internet_troubleshoot()
        
       
 elif choice == "2":
       print("2. Website not loading")
       website_troubleshoot()
   
 elif choice == "3":
       print("3. Slow internet")
       slow_internet_troubleshoot()


    
 elif choice == "4":
  print("4. Exit")
  break
  
  
 else:
      print("Invalid choice")
  


       






   



