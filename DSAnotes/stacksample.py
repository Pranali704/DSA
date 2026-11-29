
# Railway Ticket Reservation using Stack

class Stack:
    def __init__(self):
        self.stack = []
        self.cancelled_ticket = None

    # Book ticket
    def push(self, ticket_id):
        self.stack.append(ticket_id)
        print("Ticket booked")

    # Display all booked tickets
    def display(self):
        if len(self.stack) == 0:
            print("No booked tickets")
        else:
            print("Booked tickets:", self.stack)

    # Cancel latest ticket
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            self.cancelled_ticket = self.stack.pop()
            print("Ticket cancelled")

    # Display cancelled ticket
    def display_cancelled(self):
        if self.cancelled_ticket is None:
            print("No ticket cancelled")
        else:
            print("Cancelled ticket:", self.cancelled_ticket)

    # Search ticket
    def search(self, ticket_id):
        if ticket_id in self.stack:
            print("Ticket found")
        else:
            print("Ticket not found")

    # Total booked tickets
    def count(self):
        print("Total booked tickets:", len(self.stack))


# Main program
s = Stack()

s.push(101)
s.push(102)
s.push(103)

s.display()

s.pop()

s.display_cancelled()

s.search(101)

s.count()
