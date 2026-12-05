def main():
    while True:
        try:
            fraction = input("fration:") #collects the fraction from the user
            x,y = fraction.split("/") #splits the fraction into two parts, x and y
            
            x= int(x)
            y= int(y)
            
            percentage = round((x/y)*100) #rounds the percentage to the nearest whole number
            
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
                        