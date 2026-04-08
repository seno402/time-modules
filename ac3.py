import random 
from datetime import datetime,timedelta
def get_random_date (start_date,end_date):
    #convert input strings to datetime objects
    start=datetime.strptime(start_date,"%m/%d/%Y")
    end=datetime.strptime(end_date,"%m/%d/%Y")
    
    #get the number of days between start and end
    delta=(end-start).days
    
    #generate a random number of days to add to start the date
    random_days=random.randint(0,delta)
    
    #calculate and return the random date
    random_date=start+timedelta(days=random_days)
    return random_date.strftime("%m/%d/%Y")

#Example usage
print("Random Date =",get_random_date("08/04/2026","1/12/2029"))