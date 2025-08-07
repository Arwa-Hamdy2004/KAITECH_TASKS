#Basic Class
class ElectricalCalculator:
    #constructor
    def __init__(self, username):
        self.__username = username   #>>private
        self.__history = []          #>>display

    
    def power_from_voltage_current(self, voltage, current):
        result = voltage * current
        self.__history.append(f"Power: {result} W")  
        return result


    def current_from_power_voltage(self, power, voltage):
        if voltage == 0:
            return "Voltage cannot be zero!"
        result = power / voltage
        self.__history.append(f"Current: {result} A")  
        return result


    def voltage_from_power_current(self, power, current):
        if current == 0:
            return "Current cannot be zero!"
        result = power / current
        self.__history.append(f"Voltage: {result} V")  
        return result

 
    def display_menu(self):
        print(f"\n hi {self.__username}!")
        print("select number :")
        print("1 Calculate Power from Voltage and Current ")
        print("2 Calculate Current from Power and Voltage ")
        print("3 Calculate Voltage from Power and Current ")
        print("4 Calculate Resistance (Ohm) from Voltage and Current")
        print("5  History")
        print("0 Exit\n")

   
    def process_choice(self, choice):
        if choice == "1":
            v = float(input("Enter voltage (V): "))
            i = float(input("Enter current (A): "))
            print(f"Power = {self.power_from_voltage_current(v, i)} W\n")
        elif choice == "2":
            p = float(input("Enter power (W): "))
            v = float(input("Enter voltage (V): "))
            print(f"Current = {self.current_from_power_voltage(p, v)} A\n")
        elif choice == "3":
            p = float(input("Enter power (W): "))
            i = float(input("Enter current (A): "))
            print(f"Voltage = {self.voltage_from_power_current(p, i)} V\n")
        elif choice == "4":
            v = float(input("Enter voltage (V): "))
            i = float(input("Enter current (A): "))
            print(f"Resistance = {self.resistance_from_voltage_current(v, i)} Ohm\n")
        elif choice == "5":
            print("Calculation History:")
            for entry in self.__history:
                print(entry)
        elif choice == "0":
            print("Exiting...")
            return False
        else:
            print("Invalid choice! Please select a valid option.\n")
        return True


   
    def run(self):
        running = True
        while running:
            self.display_menu()
            user_choice = input("Enter your choice: ")
            running = self.process_choice(user_choice)



class AdvancedCalculator(ElectricalCalculator):
    def __init__(self, username):
        super().__init__(username)  


    def resistance_from_voltage_current(self, voltage, current):
        if current == 0:
            return "Current cannot be zero!"
        return voltage / current


username=input("inter your name : ")
calc = AdvancedCalculator(username)
calc.run()
