import math 

print(" Single-Compartment Pharmacokinetic Simulator ")

dose = float(input( "ENTER THE DOSE IN (mg) : "))
Vd = float(input( " ENTER THE VOLUME OF DISTRIBUTION IN LITRE :")) # Vd is volume of distribution 
Half_life = float(input(" ENTER THE HALF LIFE IN HOURS : "))

# Calculating the variables like ke ( rate constant) and Co ( Initial plasma concentration )

Ke = 0.693/Half_life
Co = dose/Vd

print(f" calculated ke {Ke: .4f} hr^-1 ")
print(f" calculated Co {Co: .2f} mg/L \n")

print("--- 24-Hour Concentration Profile ---")

#looping through every hour from ( 0 to 24 ) 
for time in range(25):

    Ct = Co * math.exp(-Ke * time )
    print(f"Hour {time:02d}: {Ct:.2f} mg/L")

