import os
import matplotlib.pyplot as plt

def main():

    students, assignments, points, subs = {}, {}, {}, []

    with open("data/students.txt", "r") as file:


        for l in file:
            l = l.strip()
            students[l [3:]] = l[ :3 ]


    with open("data/assignments.txt", "r") as file:

        lines = file.read().splitlines()
        for z in range(0, len(lines), 3):
            name = lines[z]
            a = lines[z + 1]

            assignments[name] = a
            points[a] = int(lines[z + 2])

    for filename in os.listdir("data/submissions"):


        if filename.endswith(".txt"):

            with open("data/submissions/" + filename, "r") as file:

                general = file.read().strip()
                info = general.split("|")
                subs.append((info[0], info[1], int(info[2])))

    print("1. Student grade\n2. Assignment statistics\n3. Assignment graph\n")

    choice = int(input("Enter your selection: "))

    if choice == 1:

        name = input("What is the student's name: ")
        if name not in students:
            print("Student not found")
            return

        total = 0

        for s, a, score in subs:
            if s == students[name]:
                total += points[a] * score / 100

        print(f"{round(total / 1000 * 100)}%")




    elif choice == 2 or choice == 3:
        name = input("What is the assignment name: ")


        if name not in assignments:
            print("Assignment not found")
            return

        scores = []

        for s, a, score in subs: 
            if a == assignments[name]: scores.append(score)

        if choice == 2:
            print(f"Min: {min(scores)}%")

            print(f"Avg: {int(sum(scores) / len(scores))}%")
            print(f"Max: {max(scores)}%")

        else:

            plt.hist(scores, bins=range(0, 101, 5))

            plt.show()

    


if __name__ == "__main__": main()