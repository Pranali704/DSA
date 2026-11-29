# Supermarket Product Management using Linked List

class Node:
    def __init__(self, pid, name, quantity, price):
        self.pid = pid
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Add product
    def add_product(self, pid, name, quantity, price):
        new_node = Node(pid, name, quantity, price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

        print("Product added")

    # Search product
    def search_product(self, pid):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                print("Product found")
                print(temp.pid, temp.name, temp.quantity, temp.price)
                return temp

            temp = temp.next

        print("Product not found")
        return None

    # Update quantity
    def update_quantity(self, pid, quantity):
        temp = self.search_product(pid)

        if temp is not None:
            temp.quantity = quantity
            print("Quantity updated")

    # Delete product
    def delete_product(self, pid):
        temp = self.head
        prev = None

        while temp is not None:
            if temp.pid == pid:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Product deleted")
                return

            prev = temp
            temp = temp.next

        print("Product not found")

    # Display all products
    def display(self):
        temp = self.head

        if temp is None:
            print("No products")
            return

        while temp is not None:
            print(temp.pid, temp.name, temp.quantity, temp.price)
            temp = temp.next

    # Highest price
    def highest_price(self):
        temp = self.head

        if temp is None:
            print("No products")
            return

        highest = temp

        while temp is not None:
            if temp.price > highest.price:
                highest = temp

            temp = temp.next

        print("Highest priced product:")
        print(highest.pid, highest.name, highest.price)

    # Quantity below limit
    def below_limit(self, limit):
        temp = self.head

        while temp is not None:
            if temp.quantity < limit:
                print(temp.pid, temp.name, temp.quantity)

            temp = temp.next


# Main program
l = LinkedList()

l.add_product(101, "Laptop", 10, 50000)
l.add_product(102, "Mouse", 5, 500)
l.add_product(103, "Keyboard", 3, 1000)

l.display()

l.search_product(102)

l.update_quantity(102, 20)

l.delete_product(103)

l.highest_price()

l.below_limit(8)