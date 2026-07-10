"""
Single-Compartment Pharmacokinetic (PK) Simulator
This script calculates and displays a 24-hour drug concentration profile 
for a patient following an Intravenous (IV) Bolus administration.
"""

import math 

def main():
    """
    The main execution function. This handles all user interactions, 
    captures the raw pharmacological data, and ensures the inputs are valid 
    numbers before passing them to the math engine.
    """
    print("--- IV Bolus PK Simulator ---")


    # Start an infinite loop to ensure we get valid input from the user
    while True:
      try:
           # Capture inputs and convert them from text to decimal numbers (floats)
           dose = float(input("enter the dose in mg :"))
           half_life = float(input("enter the half life in hours : "))
           Vd = float(input("enter the volume of distribution :"))

           # If all inputs are valid numbers, break out of the while loop
           break
      
      except ValueError:
         # If the user types a letter or word, catch the error and ask again
         print( " plese try to enter the numeric input : try agin  ")

    # Pass the validated user data to our core calculation engine
    calculate_concentration(dose , half_life ,Vd)



def calculate_concentration( dose : float , half_life : float , Vd : float , hours: int =  24 ):
    """
    The core math engine. Applies first-order elimination kinetics to calculate 
    drug clearance over a specified time period.

    """
    
    # Calculate the Elimination Rate Constant (Ke) and initial plasma concentration
    ke = 0.693/half_life
    Co = dose/Vd
    
    # Print the baseline constants formatted to 4 decimal places
    print(f"the value of Ke is {ke :.4f} hour^-1")  
    print(f"the value of the initial plasma concentartion is (Co) {Co :.4f}")
    print("--- 24-Hour Concentration Profile ---") 
    
    
    # Loop through every hour from 0 up to the specified hours (default 24)
    for time in range(hours + 1):
      # Apply the first-order integrated rate equation: Ct = Co * e^(-Ke * t)
      Ct = Co * math.exp(-ke * time )
      # Print the results for each hour, formatting the time as 2 digits 
      # the concentration to 4 decimal places
      print(f"Hour {time:02d}: {Ct:.4f} mg/L")

# The Execution Guard: Ensures main() only runs if this script is executed directly
if __name__ == "__main__":
   main()

