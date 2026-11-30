def dollars_to_float(d):
    return float(d.replace("$", ""))

def percent_to_float(p):
    return float(p.replace("%", ""))/100

def main():
    dollars = input("How much was the meal? ")
    percent = input("what percentage would you like to tip? ")
    tip = dollars_to_float(dollars)*percent_to_float(percent)
    print(f"leave ${tip:.2f}as a tip")
    
    
main()   