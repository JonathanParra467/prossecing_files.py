"""
Open sales_totals in read mode (Download the start file)
Read each line in a loop
Strip newline and convert to float
Add to running total
Count the lines
Format and print each number
Print the total, count, and average
Use a main() function
Use try and except for errors
"""

def main():

    total = 0.0
    count = 0
    


    try:
        with open('sales_totals.txt', "r") as file:
            lines = file.readlines()
            file.close()

            print(lines)

            for i in lines:
        
                number = float(i.strip())

                total += number

            

        print(f"Total: {total}")
        print(f"Number of entries: {len(lines)}")
        print(f"Average: {total/len(lines)}")

    except IOError:
            print("An IOError has occurred.")
   
        

main()