import re

pattern = r'\\w'
text = r"Hello, world! This is a test \w."
matches = re.findall(pattern, text)
print(matches)   


str = 'an example word:cat!!'
match = re.search(r'word:\w\w\w', str)
print(match)  # Output: <re.Match object; span=(11, 24), match='word:cat'>
# If-statement after search() tests if it succeeded
if match:
  print('found', match.group()) ## 'found word:cat'
else:
  print('did not find')

## Search for pattern 'iii' in string 'piiig'.
## All of the pattern must match, but it may appear anywhere.
## On success, match.group() is matched text.
match = re.search(r'iii', 'piiig') # found, match.group() == "iii"
match = re.search(r'igs', 'piiig') # not found, match == None

## . = any char but \n
match = re.search(r'..g', 'piiig') # found, match.group() == "iig"

## \d = digit char, \w = word char
match = re.search(r'\d\d\d', 'p123g') # found, match.group() == "123"
match = re.search(r'\w\w\w', '@@abcd!!') # found, match.group() == "abc"

#Email validtaion

pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
email = "test@example.com"
result = re.match(pattern, email)
if result:
  print(f"Valid email address: {email}")
else:
  print(f"Invalid email address: {email}")

#re using the non-greedy version of greedy quantifiers

pattern = r'<.*?>'
text = "<div><p>Some text</p></div>"
prog = re.compile(pattern)
match = prog.search(text)
print(match.group())  

"""
Possessive quantifiers (*+, ++, ?+) behave like greedy quantifiers but prevent backtracking.
They match as much as possible and do not give up characters if the remaining pattern fails.

Examples:
    a*a   matches 'aaaa' because backtracking allows the last 'a' to match.
    a*+a  fails on 'aaaa' because a*+ consumes all characters and cannot backtrack.

Equivalents:
    x*+  == (?>x*)
    x++  == (?>x+)
    x?+  == (?>x?)
"""

pattern = r'a*+aa'
text = "aaaaa"
match = re.search(pattern, text)
if match:  
  print(match.group())
else:
  print("No match found.")

pattern = r'(?>a*)aa'
text = "aaaaa"
match = re.search(pattern, text)
if match:  
  print(match.group())
else:  print("No match found.")

"""
Possessive range quantifiers ({m,n}+) match between m and n repetitions
while preventing backtracking. They consume as many matches as possible
and do not release characters if the remaining pattern fails.

Example:
    a{3,5}aa   matches 'aaaaaa' by backtracking from 5 to 4 matches.
    a{3,5}+aa  fails because {3,5}+ consumes 5 'a's and cannot backtrack.

Equivalent:
    x{m,n}+ == (?>x{m,n})
"""

