
# Examination Result Management using BST

class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert score
    def insert(self, value):
        new_node = Node(value)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if value < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left

            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    # Display in ascending order
    def inorder(self, rt):
        if rt is not None:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)

    # Search score
    def search(self, rt, value):
        if rt is None:
            return False

        if rt.data == value:
            return True

        if value < rt.data:
            return self.search(rt.left, value)

        return self.search(rt.right, value)

    # Find lowest score
    def minimum(self, rt):
        if rt is None:
            return None

        while rt.left is not None:
            rt = rt.left

        return rt.data

    # Find highest score
    def maximum(self, rt):
        if rt is None:
            return None

        while rt.right is not None:
            rt = rt.right

        return rt.data

    # Count scores above 50
    def count_above_50(self, rt):
        if rt is None:
            return 0

        count = 0

        if rt.data > 50:
            count = 1

        return count + self.count_above_50(rt.left) + self.count_above_50(rt.right)

    # Delete score
    def delete(self, rt, value):
        if rt is None:
            return rt

        if value < rt.data:
            rt.left = self.delete(rt.left, value)

        elif value > rt.data:
            rt.right = self.delete(rt.right, value)

        else:
            # No child
            if rt.left is None and rt.right is None:
                return None

            # Only right child
            elif rt.left is None:
                return rt.right

            # Only left child
            elif rt.right is None:
                return rt.left

            # Two children
            temp = self.minimum_node(rt.right)
            rt.data = temp.data
            rt.right = self.delete(rt.right, temp.data)

        return rt

    # Find minimum node
    def minimum_node(self, rt):
        while rt.left is not None:
            rt = rt.left

        return rt

    # Calculate sum and count
    def sum_scores(self, rt):
        if rt is None:
            return 0

        return rt.data + self.sum_scores(rt.left) + self.sum_scores(rt.right)

    def count_nodes(self, rt):
        if rt is None:
            return 0

        return 1 + self.count_nodes(rt.left) + self.count_nodes(rt.right)

    # Average score
    def average(self):
        total = self.sum_scores(self.root)
        count = self.count_nodes(self.root)

        if count == 0:
            print("No scores")
        else:
            print("Average score:", total / count)


# Main program
b = BST()

scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

for score in scores:
    b.insert(score)

print("Ascending order:")
b.inorder(b.root)

print("\nLowest score:", b.minimum(b.root))
print("Highest score:", b.maximum(b.root))

print("Scores above 50:", b.count_above_50(b.root))

if b.search(b.root, 85):
    print("Score found")
else:
    print("Score not found")

# Delete score 67
b.root = b.delete(b.root, 67)

print("After deleting 67:")
b.inorder(b.root)

print()

b.average()
