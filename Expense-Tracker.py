import json
from datetime import date

try:
   with open("expenses.json" , "r" , encoding="utf-8") as f:
     totals = json.load(f)
     if not isinstance(totals, list):
      totals = []
except (FileNotFoundError, json.JSONDecodeError):
   totals = []

def add(category,amount,totals):
   a = {"category":category ,"amount":amount,"date":date.today().isoformat()}
   totals.append(a)

menu = '''
----------------------------------------
Please choose an option.

1-Add an expense
2-Show a report
3-Exit

your choice :'''
print("welcome to Expense Tracker!")
while True :
   try :
      choice = int(input(menu))
   except ValueError :
      print("you should choose a valid option!")
      continue
   if choice == 1:
      while True :
         category = input("please enter the category:").strip().lower()
         if category.strip():
            break
         else:
            print("category can't be empty")
      while True:
         try:
             amount = int(input("please enter the amount:"))
             if amount > 0 :
                break
             else:
                print("amount must be positive!")
         except ValueError:
             print("enter a number bro")
             continue
      add(category,amount,totals)
      with open("expenses.json" , "w" , encoding="utf-8") as f:
        json.dump(totals,f,ensure_ascii=False,indent=4)
      print("expense added successfully!")
   elif choice == 2:
      if totals:
         summary = {}
         for item in totals :
           #print(item["category"],"-",item["amount"],"-",item["date"])
           if item["category"] in summary :
              summary[item["category"]] += item["amount"]
           else:
              summary[item["category"]] = item["amount"]
         for item in summary:
              print(item , summary[item])
         print(f"sum:{sum(summary.values())}")
      else:
         print("there is no expense!")
      
   elif choice ==3:
      print("good bye!")
      break
   else:
      print("are u idiot?")