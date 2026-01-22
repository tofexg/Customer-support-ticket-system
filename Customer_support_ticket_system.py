support_tickets = []

def create_ticket():
    customer = input("Enter customer name: ")
    issue = input("Describe the issue: ")
    support_tickets.append({
        "customer": customer,
        "issue": issue
    })
    print("Support ticket created")

def view_tickets():
    if not support_tickets:
        print("No support tickets found")
    else:
        for t in support_tickets:
            print("Customer:", t["customer"])
            print("Issue:", t["issue"])
            print("------------------")

def main():
    while True:
        print("1. Create Ticket")
        print("2. View Tickets")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_tickets()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

main()
