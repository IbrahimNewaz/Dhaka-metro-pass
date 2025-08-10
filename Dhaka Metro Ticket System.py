# DHAKA MASS TRANSIT COMPANY LIMITED (DMTCL)
# Dhaka Metro Ticket or Pass Booth Information

print("Dhaka Metro Ticket Booth Motijheel")
print("Movement Time Table !!! .... ")
print("Every 10 minutes from At Morning 08.30 AM to 11.00 PM Night")
print("MRT Ticket and MRT Pass Buying Time")
print("Morning 7.00 AM TO 11.00 PM Night")
print("Weekly closed Tuesday")
print("Stoppage !!! Motijheel To Gulisitan, Pressclub, KakrailMor, Malibagh, MogBazar, SahtRasta, Nabisco,")
print("Mohakhali Aamtola, ChairmanBari, Kakoli, MES, Kurill, Airport, Uttara Azimpur, Uttara Abdullapur\n")

# Dhaka Metro Ticket or Pass Buying Function

print("Welcome To Dhaka Metro Ticket and Pass Collect Center")
name = input("Please Write Your Name in Below\n: ").strip().upper()
print("Hello " + name + " Welcome To Dhaka Metro Motijheel Station")

# Ticket And Pass Vending Machine

print("Dhaka Metro Ticket And Pass Vending Machine")
print("If You Already Collected Your Pass or Ticket ...Please Go To The Platform Zone")
print("If Not Collected You Pass Yet !!! Please Buy Your Pass")

buying = input("Dear " + name + " What You Would Like To Buy For Today (Pass / Ticket)???\n: ").strip().capitalize()

if buying == "Pass":
    print(name + " You Have To Enrolled Your Self Though Your NID Card Number")
    nid = input("Type Your NID Card Number Below \n: ")
    print("Would You Like to Buy Yearly or Half Yearly ?")
    print("Be Advice !!! One Person Can Buy Only One Pass For An Year or Half Year Thank You")
    print("After Purchase You Will Be Eligible For Unlimited Ride For Whole Year Or Half Year")

    duration = input("Choose Duration (Yearly or Half Yearly)???\n: ").strip().capitalize()
    if duration == "Yearly":
        print("Dear " + name + " Please Pay 2000/- BDT Only")
        print("You Can Pay The Price Though Your ATM Card ")
        pass_payment = input("Type Your Payment Option Card or Cash ???\n").strip().capitalize()
        if pass_payment == "Card":
            print("Enter Your ATM Card Number Below")
            card_number = input("\n:")
            print("We Are Receiving Payment From The Card Number: " + str(card_number) + " Thank You")
            print("Thank You For Taking Our Service")
            print("If Anything Wrong  Into The purchase, Please Contract Our Toll Free Customer Care Number 365247")
            exit()

        else:
            print("Put Your Cash In To The Vending Machine")
            print(name + " Your NID Card Number: " + str(nid) + " We Are Receiving Cash From You Thank You")
            print("Be Advice " + name + " Maximum Change Will Be Only 700/- BDT.")
            print("Your Pass Is Under Printing Process, You Have To Wait For 20 Seconds MAX.")
            print("Thank You For Taking Our Service")
            print("If Anything Wrong  Into The purchase, Please Contract Our Toll Free Customer Care Number 365247")
            exit()
    else:
        print("Dear " + name + " Please Pay 1000/- BDT Only")
        print("You Can Pay The Price Though Your ATM Card ")
        pass_payment = input("Type Your Payment Option (Card or Cash)???\n:").strip().capitalize()
        if pass_payment == "Card":
            print("Enter Your ATM Card Number Below")
            card_number = input("\n:")
            print("We Are Receiving Payment From The Card Number: " + str(card_number) + " Thank You")
            print("Thank You For Taking Our Service")
            print("If Anything Wrong  Into The purchase, Please Contract Our Toll Free Customer Care Number 365247")
            exit()

        else:
            print("Put Your Cash In To The Vending Machine")
            print(name + " Your NID Card Number: " + str(nid) + " We Are Receiving Cash From You Thank You")
            print("Be Advice " + name + " Maximum Change Will Be Only 700/- BDT.")
            print("Your Pass Is Under Printing Process, You Have To Wait For 20 Seconds MAX.")
            print("Thank You For Taking Our Service")
            print("If Anything Wrong  Into The purchase, Please Contract Our Toll Free Customer Care Number 365247")
            exit()


else:
    print(f"Wellcome {name} To Dhaka Metro Ticket Vending Machine !!!")
    print("Showing Ticket Cost \n")
    print("Motijheel To Gullstan                      -       05.00/BDT")
    print("Motijheel To Pressculb                     -       10.00/BDT")
    print("Motijheel To Kakrailmor                    -       15.00/BDT")
    print("Motijheel To Malibagh                      -       20.00/BDT")
    print("Motijheel To Mogbazar                      -       25.00/BDT")
    print("Motijheel To Sahtrasta                     -       30.00/BDT")
    print("Motijheel To Nabisco                       -       35.00/BDT")
    print("Motijheel To Mohakhali Aamtola             -       40.00/BDT")
    print("Motijheel To ChairmanBari                  -       45.00/BDT")
    print("Motijheel To Kakoli                        -       50.00/BDT")
    print("Motijheel To MES                           -       55.00/BDT")
    print("Motijheel To Kurill                        -       60.00/BDT")
    print("Motijheel To Airport                       -       65.00/BDT")
    print("Motijheel To Azampur                       -       70.00/BDT")
    print("Motijheel To Abdullapur                    -       75.00/BDT\n")

    ticket = input("Type Your destination\n: ").strip().capitalize()
    quantity = input("How Many Ticket You Want To Buy\n: ")
    print(name + " You Are Asking To Buy " + quantity + " Ticket/Tickets From Motijheel To " + ticket + " Thank You")
    # Declaring variable of full Ticket Price Below :

    gullstan = 5
    pressculb = 10
    kakrailmor = 15
    malibagh = 20
    mogbazar = 25
    sahtrasta = 30
    nabisco = 35
    mohakhali_amtola = 40
    chairmanbari = 45
    kakoli = 50
    mes = 55
    kurill = 60
    airport = 65
    azammpur = 70
    abdullapur = 75

    if ticket == "Gullstan":
        ticket_prise = gullstan * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Pressclub":
        ticket_prise = pressculb * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Kakrailmor":
        ticket_prise = kakrailmor * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Malibagh":
        ticket_prise = malibagh * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Mogbazar":
        ticket_prise = mogbazar * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Sahtrasta":
        ticket_prise = sahtrasta * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Nabisco":
        ticket_prise = nabisco * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Mohakhali aamtola":
        ticket_prise = mohakhali_amtola * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Chairmanbari":
        ticket_prise = chairmanbari * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Kakoli":
        ticket_prise = kakoli * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Mes":
        ticket_prise = mes * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Kurill":
        ticket_prise = kurill * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Airport":
        ticket_prise = airport * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Azampur":
        ticket_prise = azammpur * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    elif ticket == "Abdullapur":
        ticket_prise = abdullapur * int(quantity)
        print(name + " Your Total Ticket Prise Is " + str(ticket_prise) + " BDT . Thank You")

    print("You Can Pay The Price Though  Cash And Also From Your ATM Card Too.. ")
    print(name + " What Will Be Your Payment Option (Card or Cash) ???")
    ticket_payment = input("Type Your Payment Option in Below\n:").strip().capitalize()
    if ticket_payment == "Card":
        print("Please Enter Your ATM Card Number")
        card_number = input(" Type Your Card Number in Below:\n")
        print(" Dear " + name + " We Got the Ticket Payment From Your Given card number Which is  " + str(
            card_number) + " Thank You")
    else:
        print("Put Your Cash In To The Vending Machine")
        print("Be Advice " + name + " Maximum Change Will Be Only 100/- BDT.")

    print("Your Ticket Is Under Printing Process, You Have To Wait For 20 Seconds Max.")
    print("Thank You For Taking Our Service")
    print("If Anything Wrong  Into The purchase, Please Contract Our Toll Free Customer Care Number 365247")
    exit()
