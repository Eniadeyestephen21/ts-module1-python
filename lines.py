import sys

def main():
    # check command line arguments 
    if len(sys.argv) < 2:
        sys.exit("Too few command line arguments")
        
    elif len(sys.argv) > 2:
        sys.exit("Too many command line arguments")
        
    #check the file extension
    if not sys.argv[1].endswith(".py"):
        sys.exit("Not a python file")
        
    try:
        with open(sys.argv[1])as file:
            lines = file.readlines()
            
    except FileNotFoundError:
        sys.exit("file does not exist")
        
    #count the number of lines in the file
    
    count = 0
    
    for line in lines:
        if line.lstrip().startswith("#"):
            continue
        
        if line.strip() == "":
            continue
        count += 1
     
    print(count)
    
    
main()    
                               
        