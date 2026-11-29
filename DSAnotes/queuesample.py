
# Hospital Patient Management using Priority Queue

class Patient:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority


class PriorityQueue:
    def __init__(self):
        self.queue = []

    # Add patient
    def enqueue(self, pid, name, priority):
        new_patient = Patient(pid, name, priority)

        i = 0

        # Insert according to priority
        while i < len(self.queue):
            if priority < self.queue[i].priority:
                break

            i = i + 1

        self.queue.insert(i, new_patient)

        print("Patient added")

    # Display next patient
    def display_next(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            p = self.queue[0]
            print("Next patient:", p.pid, p.name, p.priority)

    # Remove patient after treatment
    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            p = self.queue.pop(0)
            print("Patient treated:", p.pid, p.name)

    # Display all waiting patients
    def display_all(self):
        if len(self.queue) == 0:
            print("No waiting patients")
        else:
            for p in self.queue:
                print(p.pid, p.name, p.priority)


# Main program
q = PriorityQueue()

q.enqueue(101, "Amit", 3)
q.enqueue(102, "Rahul", 1)
q.enqueue(103, "Sneha", 2)
q.enqueue(104, "Priya", 1)

q.display_all()

q.display_next()

q.dequeue()

q.display_all()
