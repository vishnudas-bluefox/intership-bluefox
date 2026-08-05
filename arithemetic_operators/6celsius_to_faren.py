def temp():
    selected_option=int(input("Enter the choice:\n1.Fahrenheit to Celsius\n2.Celsius to Fahrenheit\n..Enter the choice:"))
    if selected_option==1:
        faren=float(input("Enter temperature in Fahrenheit: "))
        celsius=(faren-32)*5/9
        print("The tempertaure in celsius:",celsius)
    elif selected_option==2:
        celsius=float(input("Enter the temperature in clecius:"))
        faren=(celsius*9/5)+32
        print("The temperature in fahrenheit:",faren)
    else:
        print("No Answer")
    
temp()