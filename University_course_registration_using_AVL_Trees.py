class CourseNode:
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name
        self.left = None
        self.right = None
        self.height = 1


def get_height(node):
    return node.height if node else 0


def update_height(node):
    node.height = 1 + max(get_height(node.left), get_height(node.right))


def get_balance(node):
    return get_height(node.left) - get_height(node.right) if node else 0


def rotate_right(y):
    x = y.left
    t2 = x.right

    x.right = y
    y.left = t2

    update_height(y)
    update_height(x)
    return x


def rotate_left(x):
    y = x.right
    t2 = y.left

    y.left = x
    x.right = t2

    update_height(x)
    update_height(y)
    return y


def insert_course(root, course_id, course_name):
    if root is None:
        return CourseNode(course_id, course_name)

    if course_id < root.course_id:
        root.left = insert_course(root.left, course_id, course_name)
    elif course_id > root.course_id:
        root.right = insert_course(root.right, course_id, course_name)
    else:
        print(f"Course ID {course_id} already exists. Skipping insertion.")
        return root

    update_height(root)
    balance = get_balance(root)

    if balance > 1 and course_id < root.left.course_id:
        return rotate_right(root)

    if balance < -1 and course_id > root.right.course_id:
        return rotate_left(root)

    if balance > 1 and course_id > root.left.course_id:
        root.left = rotate_left(root.left)
        return rotate_right(root)

    if balance < -1 and course_id < root.right.course_id:
        root.right = rotate_right(root.right)
        return rotate_left(root)

    return root


def search_course(root, course_id):
    current = root
    while current:
        if course_id == current.course_id:
            return current
        current = current.left if course_id < current.course_id else current.right
    return None


def inorder_traversal(root, result=None):
    if result is None:
        result = []
    if root:
        inorder_traversal(root.left, result)
        result.append((root.course_id, root.course_name))
        inorder_traversal(root.right, result)
    return result


def preorder_traversal(root, result=None):
    if result is None:
        result = []
    if root:
        result.append((root.course_id, root.course_name))
        preorder_traversal(root.left, result)
        preorder_traversal(root.right, result)
    return result


def postorder_traversal(root, result=None):
    if result is None:
        result = []
    if root:
        postorder_traversal(root.left, result)
        postorder_traversal(root.right, result)
        result.append((root.course_id, root.course_name))
    return result


def display_menu():
    print("\nUniversity Course Registration Using AVL Trees")
    print("1. Insert a course")
    print("2. Search for a course by ID")
    print("3. Display courses (inorder)")
    print("4. Display courses (preorder)")
    print("5. Display courses (postorder)")
    print("6. Exit")


def main():
    root = None

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            try:
                course_id = int(input("Enter course ID: ").strip())
            except ValueError:
                print("Invalid course ID. Please enter an integer.")
                continue
            course_name = input("Enter course name: ").strip()
            if not course_name:
                print("Course name cannot be empty.")
                continue
            root = insert_course(root, course_id, course_name)
            print(f"Inserted course ID {course_id}: {course_name}")

        elif choice == "2":
            if root is None:
                print("No courses available to search.")
                continue
            try:
                course_id = int(input("Enter course ID to search: ").strip())
            except ValueError:
                print("Invalid course ID. Please enter an integer.")
                continue
            node = search_course(root, course_id)
            if node:
                print(
                    f"Course found: ID={node.course_id}, Name={node.course_name}")
            else:
                print(f"Course ID {course_id} not found.")

        elif choice == "3":
            if root is None:
                print("No courses available to display.")
                continue
            print("\nCourses in inorder traversal:")
            for cid, name in inorder_traversal(root):
                print(f"ID={cid}, Name={name}")

        elif choice == "4":
            if root is None:
                print("No courses available to display.")
                continue
            print("\nCourses in preorder traversal:")
            for cid, name in preorder_traversal(root):
                print(f"ID={cid}, Name={name}")

        elif choice == "5":
            if root is None:
                print("No courses available to display.")
                continue
            print("\nCourses in postorder traversal:")
            for cid, name in postorder_traversal(root):
                print(f"ID={cid}, Name={name}")

        elif choice == "6":
            print("Exiting course registration system.")
            break

        else:
            print("Invalid choice. Please select a valid option.")


if __name__ == "__main__":
    main()
