import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database, 'r') as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data, indent=4))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k = 3)
        num = random.choices(string.digits, k = 3)
        spchar = random.choices("!@#$%^&*", k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)


    def createAccount(self):
        info = {
            "name": input("Tell your name :- "),
            "age": int(input("Tell your age :- ")),
            "email": input("Tell your email :- "),
            "pin": int(input("Tell your 4 number pin :- ")),
            "accountNo.": Bank.__accountgenerate(),
            "balance": 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("Sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please note down your account number")

            Bank.data.append(info)
        
            Bank.__update()


    def depositMoney(self):
        accNumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin as well :- "))

        userData = [i for i in Bank.data if i['accountNo.'] == accNumber and i['pin'] == pin]

        if userData == False:
            print("Sorry no data found")

        else:
            amount = int(input("How much you want to deposit :- "))
            if amount > 10_000 or amount < 0:
                print("Sorry the amount is too much, you can deposit below 10,000 and above 0")

            else:
                userData[0]['balance'] += amount
                Bank.__update()
                print("Amount deposited successfully")

    
    def withdrawMoney(self):
        accNumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin as well :- "))

        userData = [i for i in Bank.data if i['accountNo.'] == accNumber and i['pin'] == pin]

        if userData == False:
            print("Sorry no data found")

        else:
            amount = int(input("How much you want to withdraw :- "))
            if amount > userData[0]['balance']:
                print("Sorry you don't have that much money")

            else:
                userData[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdrawn successfully")


    def showDetails(self):
        accNumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin as well :- "))

        userData = [i for i in Bank.data if i['accountNo.'] == accNumber and i['pin'] == pin]

        print("Your information are :- \n")
        print("-----------------------------------------------------------------------------")
        for i in userData[0]:
            print(f"{i} : {userData[0][i]}")

    
    def updateDetails(self):
        accNumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin as well :- "))

        userData = [i for i in Bank.data if i['accountNo.'] == accNumber and i['pin'] == pin]

        if userData == False:
            print("No such user found!!")
        
        else:
            print("You cannot change the age, account number and balance")

            print("Fill the details for change or leave it empty if no change")

            newData = {
                "name": input("Please tell your new name or press enter :- "),
                "email": input("Please tell your new email or press enter :- "),
                "pin": input("Please tell your new pin or press enter :- "),
            }

            if newData["name"] == "":
                newData["name"] = userData[0]["name"]

            if newData["email"] == "":
                newData["email"] = userData[0]["email"]

            if newData["pin"] == "":
                newData["pin"] = userData[0]["pin"]

            newData['age'] = userData[0]['age']
            newData['accountNo.'] = userData[0]['accountNo.']
            newData['balance'] = userData[0]['balance']

            if type(newData['pin']) == str:
                newData['pin'] = int(newData['pin'])

            for i in newData:
                if newData[i] == userData[0][i]:
                    continue
                else:
                    userData[0][i] = newData[i]

            Bank.__update()
            print("Details updated successfully")


    def deleteAccount(self):
        accNumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin as well :- "))

        userData = [i for i in Bank.data if i['accountNo.'] == accNumber and i['pin'] == pin]

        if userData == False:
            print("No such data exists!!")

        else:
            check = input("Press y if you want to delete your account :- ")
            if check == 'n' or check == 'N':
                print("Bypassed")
            else:
                index = Bank.data.index(userData[0])
                Bank.data.pop(index)
                print("Account deleted successfully")
                Bank.__update()


def main():
    user = Bank()
    print("Press 1 for creating an account")
    print("Press 2 for depositing money in the bank")
    print("Press 3 for withdrawing the money from the bank")
    print("Press 4 for details: ")
    print("Press 5 for updating the details")
    print("Press 6 for deleting your account")

    check = int(input("Tell your response :- "))

    if check == 1:
        user.createAccount()

    if check == 2:
        user.depositMoney()

    if check == 3:
        user.withdrawMoney()

    if check == 4:
        user.showDetails()

    if check == 5:
        user.updateDetails()

    if check == 6:
        user.deleteAccount()


if __name__ == "__main__":
    main()