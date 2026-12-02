def reverse_string(str_to_reverse):
    return str_to_reverse[::-1]


def task_answer(xs):
    odd_length = list(filter(lambda x: len(x) % 2 != 0, xs))
    reversed_string = []
    for x in range(len(odd_length)):
        reversed_string.append(reverse_string(odd_length[x]))
    return reversed_string

if __name__ == "__main__":
    str_list = ["this", "IS", "a", "list", "of", "a", "few", "strings"]
    result = task_answer(str_list)
    print(result)  # should print ['a', 'a', 'wef', 'sgnirts']