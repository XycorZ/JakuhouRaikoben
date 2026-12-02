def initials(*args):
    initials=[]
    for x in range(len(args)):
        initials.append(args[x][0])
        initials.append(".")
    initials.pop()
    letters=''.join(initials)

    return letters

    pass


if __name__ == "__main__":
    print(initials("James", "Marshall", "Hendrix"))  # should print the return value of "J.M.H"
    print(initials("John", "Ronald", "Reuel", "Tolkien"))  # should print the return value of "J.R.R.T"