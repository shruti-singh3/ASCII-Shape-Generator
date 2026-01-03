def square(n):
    for _ in range(n):
        print("* " * n)

def rectangle(w, h):
    for _ in range(h):
        print("* " * w)

def right_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)

def pyramid(n):
    for i in range(n):
        print(" " * (n - i - 1) + "* " * (i + 1))

def diamond(n):
    for i in range(n):
        print(" " * (n - i - 1) + "* " * (i + 1))
    for i in range(n - 2, -1, -1):
        print(" " * (n - i - 1) + "* " * (i + 1))

def circle(radius):
    for y in range(-radius, radius + 1):
        for x in range(-radius, radius + 1):
            if x*x + y*y <= radius*radius:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

if __name__ == "__main__":
    print("🔷 ASCII Shape Generator")
    print("1. Square")
    print("2. Rectangle")
    print("3. Right Triangle")
    print("4. Pyramid")
    print("5. Diamond")
    print("6. Circle")

    choice = int(input("Choose a shape (1–6): "))

    if choice == 1:
        n = int(input("Enter size: "))
        square(n)

    elif choice == 2:
        w = int(input("Enter width: "))
        h = int(input("Enter height: "))
        rectangle(w, h)

    elif choice == 3:
        n = int(input("Enter height: "))
        right_triangle(n)

    elif choice == 4:
        n = int(input("Enter height: "))
        pyramid(n)

    elif choice == 5:
        n = int(input("Enter half height: "))
        diamond(n)

    elif choice == 6:
        r = int(input("Enter radius: "))
        circle(r)

    else:
        print("Invalid choice")
