print("==========================================")
print("MI CALCULADORA ")
print("==========================================")
while True:
    print("")
    print("que aparision deseas realizar?")
    print("1.suma")
    print("2.restar")
    print("3.multiplicar")
    print("4.dividir")
    print("5.potencia")
    print("6.radicasion")
    print("7.salir")
    print("============")
    
    opcion = input("elige una opsion")

if opcion == "1":
   num1 = input ("Ingresa el primer numero")
   num1 = int (num1)
   num2 = input("Ingresa el segundo")
   print("El resultado de la suma es",num1+num2)

elif opcion == "2":
   num1 = input ("ingresa el primer numero")
   num1 = int (num1)
   num2 = input ("ingresa el segundo numero")
   num2 = int (num2)
   print ("el resultado de la resta es ",num1-num2)
elif opcion == "3":
   num1 = input ("ingresa el primer numero")
   num1 = int (num1)
   num2 = input ("ingresa el segumgo numero ")
   num2 = input (num2)
   print ("el resultado de la multiplicasion es",num1*num2)
elif opcion == "4":
   num1 = input ("ingresa el prier numero")
   num1 = int (num1)
   num2 = input ("ingresa el segundo numero")
   num2  = input (num2)
   print ("el resultado de la  divicion es ",num1/num2)
elif opcion == "5":
   num1 = input("ingresa el primer numero")
   num1 = int(num1)
   num2 = input("ingresa el segundo numero")
   num2 = input(num2)
   print ("el resultado de la potencia es " ,num1**num2)
elif opcion == "6":
   num1 = input ("ingresa el primer numero")
   num1 = input (num1)
   num2 = input ("ingresa el segundo numero")
   num2 = input (num2)
   print = input ("el resultado de la radiacion" ,num1**(1/num2))
elif opcion == "7":
   print ("gracias por usar mi calculadora")
   breaK
else :
   print("================================================")
   print("                 hasta pronto bye          ")
   print("=================================================")

 










