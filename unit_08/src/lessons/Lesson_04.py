from tracer import trace

@trace
def string_list_concat(string_list):
  """ Concatenates a list of strings into a single string
  eg. ["This", "is", "a", "list", "of", "strings"] 
  returns
  "Thisisalistofstrings"
  """
  if not string_list: #nothing in string list then return nothing
    return ""
  if len(string_list) == 1: #last item in string list then returns last item
    return string_list[0]
  else:
    return ''.join(string_list[0]) + str(string_list_concat(string_list[1:]))


@trace
def string_list_concat_with_space(string_list):
  """ Concatenates a list of strings into a single string
  eg. ["This", "is", "a", "list", "of", "strings"] 
  returns
  "This is a list of strings"
  """
  if not string_list: #same thing as function above, cos its the same func with a space. pointless ngl
    return ""
  elif len(string_list) == 1:
    return string_list[0]
  else:
    return ''.join(string_list[0]) + " " +str(string_list_concat_with_space(string_list[1:]))
  

if __name__ == "__main__":
  str_list = ["This", "is", "a", "list", "of", "strings"]
  print(string_list_concat(str_list)) # prints the return value of "Thisisalistofstrings"
  print(string_list_concat_with_space(str_list)) # prints the return value of "This is a list of strings"