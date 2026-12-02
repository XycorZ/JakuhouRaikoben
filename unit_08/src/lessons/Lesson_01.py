def is_palindrome(s):
    """ Tests if a string is a palindrome, ignore upper/lower case

  e.g. ABBA returns True
  AbBa returns True
  snake returns False

  Parameters
  ----------
  s: str
    String to test as palindrome

  Returns
  -------
  bool:
    Return True if s in a palindrome; False otherwise.
  """
    s_neutral  = s.lower()
    if s_neutral == s_neutral[::-1]:
        return True
    else:
        return False


def filter_palindromes(items):
    """ Filters a list for palindromes.

  e.g. ["ABBA", "snake", "Peep", "this"] returns ["ABBA", "Peep"]

  Parameters
  ----------
  items: list
    List of strings.

  Returns
  -------
  list:
    Filtered list of palindromes
  """
    filtered_list = []
    
    for x in items:
        if is_palindrome(x) == True:
            filtered_list.append(x)

    return filtered_list
        
            
            


if __name__ == "__main__":
    # main program when decomposed
    str_list = ["ABBA", "snake", "Peep", "this"]
    pal_list = filter_palindromes(str_list)
    print(pal_list)  # prints ['ABBA', 'Peep']

