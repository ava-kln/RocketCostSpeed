import math
print('Welcome. This program has been created for future rocket makers.\n Note that this is an unofficial approximation which could vary as we use approximative factors.')
game = str(input("You can choose between determining the price of your rocket or determining if it could escape velocity/reach orbit by typing Game1 or Game2. "))

nose_production_price = 500000
engine_production_price = 7500000
tank_production_price = 3500000
corestage_production_price = 5000000
secondstage_production_price = 4000000

aluminium_factor = 1
titanium_factor = 7
carboncomposite_factor = 15
stainlesssteel_factor = 3
nickel_factor = 10
aluminiumlithium_factor = 4

vsolidrocket = 2.8
vliquidrocket = 4
m_initial = 100


if game == "Game1" :
    
    R_Name = str(input("Enter the name of your rocket : "))
    
    print(f"Let's begin with the nose of {R_Name}.")
    while True : 
        Choice1_G1 = str(input("Please, choose between the 5 principal materials (aluminium/titanium/carbon composite/stainless steel/nickel) : "))
        if Choice1_G1 == "aluminium" :
            nose_price = nose_production_price*aluminium_factor
            print(f"The price of the nose would be about ~{nose_price}$.")
            break
        elif Choice1_G1 == "titanium" :
            nose_price = nose_production_price*titanium_factor
            print(f"The price of the nose would be about ~{nose_price}$.")
            break
        elif Choice1_G1 == "carbon composite" :
            nose_price = nose_production_price*carboncomposite_factor
            print(f"The price of the nose would be about ~{nose_price}$.")
            break
        elif Choice1_G1 == "stainless steel" :
            nose_price = nose_production_price*stainlesssteel_factor
            print(f"The price of the nose would be about ~{nose_price}$.")
            break
        elif Choice1_G1 == "nickel" :
            nose_price = nose_production_price*nickel_factor
            print(f"The price of the nose would be about ~{nose_price}$.")
            break
        else :
            print("Please enter a valid material, correctly orthographied/no capital letters (listed above in the paranthesis).")
    
    while True : 
        print(f"Then, we'll determine the price of the engine(s) fabrication.")
        Nb_engines = int(input("How many engines do your rocket have ? (can be 1) "))
        Choice2_G1 = str(input("Choose between the 5 principal materials (aluminium/titanium/carbon composite/stainless steel/nickel) : "))
        if Choice2_G1 == "aluminium" :
            engine_price = engine_production_price*aluminium_factor*Nb_engines
            print(f"The price of the engine(s) would be about ~{engine_price}$.")
            break
        elif Choice2_G1 == "titanium" :
            engine_price = engine_production_price*titanium_factor*Nb_engines
            print(f"The price of the engine(s) would be about ~{engine_price}$.")
            break
        elif Choice2_G1 == "carbon composite" :
            engine_price = engine_production_price*carboncomposite_factor*Nb_engines
            print(f"The price of the engine(s) would be about ~{engine_price}$.")
            break
        elif Choice2_G1 == "stainless steel" :
            engine_price = engine_production_price*stainlesssteel_factor*Nb_engines
            print(f"The price of the engine(s) would be about ~{engine_price}$.")
            break
        elif Choice2_G1 == "nickel" :
            engine_price = engine_production_price*nickel_factor*Nb_engines
            print(f"The price of the engine(s) would be about ~{engine_price}$.")
            break
        else :
            print("Please enter a valid material, correctly orthographied/no capital letters (listed above in the paranthesis).")
    
    while True :
        print(f"Then, we'll determine the price of the tank fabrication.")
        Choice3_G1 = str(input("Choose between the 5 principal materials (aluminium/titanium/carbon composite/stainless steel/aluminium-lithium) : "))
        if Choice3_G1 == "aluminium" :
            tank_price = tank_production_price*aluminium_factor
            print(f"The price of the tank fabrication would be about ~{tank_price}$.")
            break
        elif Choice3_G1 == "titanium" :
            tank_price = tank_production_price*titanium_factor
            print(f"The price of the tank fabrication would be about ~{tank_price}$.")
            break
        elif Choice3_G1 == "carbon composite" :
            tank_price = tank_production_price*carboncomposite_factor
            print(f"The price of the tank fabrication would be about ~{tank_price}$.")
            break
        elif Choice3_G1 == "stainless steel" :
            tank_price = tank_production_price*stainlesssteel_factor
            print(f"The price of the tank fabrication would be about ~{tank_price}$.")
            break
        elif Choice3_G1 == "aluminium-lithium" :
            tank_price = tank_production_price*aluminiumlithium_factor
            print(f"The price of the tank fabrication would be about ~{tank_price}$.")
            break
        else :
            print("Please enter a valid material, correctly orthographied/no capital letters (listed above in the paranthesis).")
    
    while True :
        print(f"Let's move on to the price of the first stage.")
        Choice4_G1 = str(input("Choose between the 5 principal materials (aluminium/titanium/carbon composite/stainless steel/aluminium-lithium) : "))
        if Choice4_G1 == "aluminium" :
            corestage_price = corestage_production_price*aluminium_factor
            print(f"The price of the first stage would be about ~{corestage_price}$.")
            break
        elif Choice4_G1 == "titanium" :
            corestage_price = corestage_production_price*titanium_factor
            print(f"The price of the first stage would be about ~{corestage_price}$.")
            break
        elif Choice4_G1 == "carbon composite" :
            corestage_price = corestage_production_price*carboncomposite_factor
            print(f"The price of the first stage would be about ~{corestage_price}$.")
            break
        elif Choice4_G1 == "stainless steel" :
            corestage_price = corestage_production_price*stainlesssteel_factor
            print(f"The price of the first stage would be about ~{corestage_price}$.")
            break
        elif Choice4_G1 == "aluminium-lithium" :
            corestage_price = corestage_production_price*aluminiumlithium_factor
            print(f"The price of the first stage would be about ~{corestage_price}$.")
            break
        else :
            print("Please enter a valid material, correctly orthographied/no capital letters (listed above in the paranthesis).")
        
    while True : 
        stages = input("Does your rocket have a 2nd stage ? (YES/NO) ")
        if stages == "YES" :
            print(f"Finally, let's fix the price of the second stage. It will be our last step as the other elements are negligible in the final cost.")
            while True :
                Choice5_G1 = str(input("Choose between the 5 principal materials (aluminium/titanium/carbon composite/stainless steel/aluminium-lithium) : "))
                if Choice5_G1 == "aluminium" :
                    secondstage_price = secondstage_production_price*aluminium_factor
                    print(f"The price of the second stage would be about ~{secondstage_price}$.")
                    break
                elif Choice5_G1 == "titanium" :
                    secondstage_price = secondstage_production_price*titanium_factor
                    print(f"The price of the second stage would be about ~{secondstage_price}$.")
                    break
                elif Choice5_G1 == "carbon composite" :
                    secondstage_price = secondstage_production_price*carboncomposite_factor
                    print(f"The price of the second stage would be about ~{secondstage_price}$.")
                    break
                elif Choice5_G1 == "stainless steel" :
                    secondstage_price = secondstage_production_price*stainlesssteel_factor
                    print(f"The price of the second stage would be about ~{secondstage_price}$.")
                    break
                elif Choice5_G1 == "aluminium-lithium" :
                    secondstage_price = secondstage_production_price*aluminiumlithium_factor
                    print(f"The price of the second stage would be about ~{secondstage_price}$.")
                    break
                else :
                    print("Please enter a valid material, correctly orthographied/no capital letters (listed above in the paranthesis).")
                
            finalprice = nose_price + engine_price + tank_price + corestage_price + secondstage_price
            break
            
        elif stages == "NO" :
            finalprice = nose_price + engine_price + tank_price + corestage_price
            break
            
        else : 
            print("Please enter a valid answer (YES/NO).")
        
    print(f"The final cost of {R_Name} would be approximatively {finalprice}$.")
    
    if finalprice <= 100000000 :
        print("Congrats, your rocket isn't considered expensive ! Equivalent : Electron (Rocketlab)")
    elif 100000000 <= finalprice <= 150000000 : 
        print("Your rocket has an average price ! Equivalent : Falcon 9 (SpaceX)")
    else :
        print("Your rocket is considered expensive. Perhaps try with different materials ? Or maybe it is designed for deep-space missions ! Equivalent : Saturn V (NASA)")
        
elif game == "Game2" :
    R_Name = str(input("Enter the name of your rocket : "))
    
    print(f"Welcome. We'll determine if {R_Name} can escape velocity or reach orbit with Tsiolkovski's equation.")
    
    
    while True : 
        v_exhaust = str(input(f"Is {R_Name} a solid rocket (type: SR) or a liquid rocket (type : LR) ? This is actually depending on the propergol it uses. "))
        if v_exhaust == "SR" : 
            v_exhaust = vsolidrocket
            break
        
        elif v_exhaust == "LR" :
            v_exhaust = vliquidrocket
            break
        
        else :
            print("Please enter a valid rocket type (SR or LR).")
            
    fuel_prctg1 = float(input("What percentage of its mass is in fuel (core stage), approximately ? "))
    
    m_final = m_initial - fuel_prctg1
        
    print("Calculating...")
    
    delta_v1 = v_exhaust*math.log(m_initial/m_final)
    
    
    while True :
        Nb_stages = int(input("Is your rocket a 1-stage or a 2-stages rocket (1/2)? "))
        if Nb_stages == 1 :
            delta_v = delta_v1
            print(f"{R_Name}'s speed is {delta_v1} km/s.")
            break
        
        elif Nb_stages == 2 : 
                fuel_prctg2 = float(input("What percentage of its mass is in fuel (second stage), approximately ? "))
                m_final2 = m_final*(1-fuel_prctg2/100)
    
                print ("Calculating...")
    
                delta_v2 = v_exhaust*math.log(m_final/m_final2)
                delta_v = delta_v1 + delta_v2 
                break 
    
        else : 
            print("Please enter a valid number of stages (1 or 2).")
     
    print(f"{R_Name}'s speed is {delta_v} km/s.")   
    if delta_v < 7.6 : 
        print(f"{R_Name} can't reach orbit nor escape velocity. Try increasing the pourcentage of fuel or the number of stages.")
        
    elif 7.6 <= delta_v < 11.2 : 
        print(f"{R_Name} can reach orbit ! Congrats. Try increasing the pourcentage of fuel if you want to escape velocity.")
        
    else : 
        print (f"5, 4, 3, 2, 1... {R_Name} can reach velocity ! To the Moon or to Mars ?")

else : 
    print("Please enter a valid answer (Game1/Game2).")
    exit()

