#ATM Process
#insert card(verify)
#card is invalid(please contact your bank)
#card is valid:
print("Available Language:Tamil,English,Hindi")
lan=input("Select your language:")
if lan=="Tamil" or lan=="English" or lan=="Hindi":
    print("Wait processing...")
    print("ATM Menu:Balance Enquiry,Deposit,PIN Change,Withdrawal.")
    option=input("Select your option:")
    if option=="Balance Enquiry":
        print("processing...")
        pin=int(input("Enter your PIN:"))
        if pin==4590:
            print("processing")
            print("Your balance : 5000")
            receipt=input("print receipt: YES/NO:")
            if receipt=="YES":
                print("Date:xx/yy/zz Balance:5000. Thank you..")
            else:
                print("Thank you visit again")
        else:
            print("Please enter correct PIN")
    else:
        if option=="Deposit":
            print("wait processing...")
            pin=int(input("Enter your PIN:"))
            if pin==4590:
                print("processing...")
                deposit_amount=int(input("Enter your amount:"))
                print("Please insert cash")
                if deposit_amount<=50000:
                    print("Deposit is successful...")
                    ob=5000
                    Balance=ob+deposit_amount
                    Balance_enquiry=input("Check Balance: YES/NO:")
                    if Balance_enquiry=="YES":
                        print(Balance)
                        receipt=input("print receipt: YES/NO:")
                        if receipt=="YES":
                            print("Date:xx/yy/zzzz")
                            print("Deposit amount:",deposit_amount)
                            print("Total amount:",Balance)
                            print("Thank you")
                        else:
                            print("Thank you visit again")
                    else:
                        print("Thank you visit again")
                else:
                    print("Try again")
            else:
                print("Please enter correct PIN")
        else:
            if option=="PIN Change":
                print("wait processing...")
                pin=int(input("Enter your PIN:"))
                if pin==4590:
                    print("processing...")
                    newpin=int(input("Enter new PIN:"))
                    if newpin>=0:
                        print("processing")
                        confirm_pin=int(input("Confirm PIN:"))
                        if confirm_pin==newpin:
                            print("PIN Changed Successfully.")
                        else:
                            ("Please enter confirm PIN")
                    else:
                        ("Please enter new PIN")
                else:
                    print("Please enter correct PIN")
            else:
                if option=="Withdrawal":
                    print("wait processing...")
                    pin=int(input("Enter your PIN:"))
                    if pin==4590:
                        print("processing...")
                        withdrawal_amount=int(input("Enter your amount:"))
                        if withdrawal_amount<=5000:
                            print("Amount withdrawal successfully")
                            Balance=5000-withdrawal_amount
                            Balance_enquiry=input("Check Balance: YES/NO:")
                            if Balance_enquiry=="YES":
                                print(Balance)
                                receipt=input("print receipt: YES/NO:")
                                if receipt=="YES":
                                    print("Date:xx/yy/zzzz")
                                    print("withdrawal amount:",withdrawal_amount)
                                    print("Remaing balance:",Balance)
                                    print("Thank you")
                                else:
                                    print("Thank you visit again")
                            else:
                                print("Thank you visit again")
                        else:
                            print("Limitted Balance")
                    else:
                        print("Please enter correct PIN")
                else:
                    ("Please select your option")
else:
    ("Please select your language")
                    

                        
                            
                            
                        
                    
                    
                    
                        
                        
