def main():
    while True:
        try:
            fraction = input("fration:")
            x,y = fraction.split("/")
            
            x= int(x)
            y= int(y)
            
            percentage = round((x/y)*100)
            
            if x > y:
                continue

            if percentage <= 1:
                print("E")
            elif percentage >= 99:
                print("F")
            else:
                print(f"{percentage}%")
            break
        except (ValueError, ZeroDivisionError):
            pass
        
main()            
                        