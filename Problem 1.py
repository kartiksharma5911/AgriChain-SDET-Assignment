def substringLength(text: str) -> int:
  empty_set = set()
  start = 0
  max_length = 0
  for idx,char in enumerate(text):
    while char in empty_set:
      empty_set.remove(text[start])
      start += 1
    empty_set.add(char)
    current_length = len(empty_set)
    if current_length > max_length:
      max_length = current_length
  return max_length 
  


if __name__ == "__main__":
  result = substringLength("abcabcbb")
  print(result)
