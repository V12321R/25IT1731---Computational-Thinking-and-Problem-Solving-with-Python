#book_ticket that calculates the total cosrt of movie tickets booked

def book_ticket(name,num_tickets,price_per_ticket=250):
    total=num_tickets*price_per_ticket
    return name, total
name=input("Enter name:")
num_tickets=int(input("Enter the number of tickets:"))
price_per_ticket=int(input("Enter the price per ticket:"))
q=input("Apply price? Y/N:")
if q.lower()=="y":
    print(book_ticket(name, num_tickets, price_per_ticket))
elif q.lower()=="n":
    print(book_ticket(name, num_tickets))
    
