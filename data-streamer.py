import csv

def csv_reader(filename, condition=None):

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)  
        
        for row in reader:
            
            row['Salary'] = int(row['Salary'])

    
            if condition:
                if condition(row):      
                    yield row
            else:
                yield row              
def high_salary(row):
    return row['Salary'] > 50000


for employee in csv_reader("employees.csv", high_salary):
    print(employee)
