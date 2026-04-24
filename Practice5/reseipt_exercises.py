import re

# 1. 
print(bool(re.fullmatch(r"a*b", "aaab")))





# 2. 
print(bool(re.fullmatch(r"a{2,3}b", "aab")))





# 3. 
print(re.findall(r"[a-z]+_[a-z]+", "hello_world python_regex"))





# 4. 
print(re.findall(r"[A-Z][a-z]+", "Python Java RegEx"))






# 5. 
print(bool(re.fullmatch(r".*ab", "random123ab")))







# 6. 
print(re.sub(r"[ ,.]", ":", "Python,RegEx.is fun"))








# 7. 
text_snake = "python_exercises_code"
print(re.sub(r'_([a-z])', lambda x: x.group(1).upper(), text_snake))







# 8. 
text_cap = "PythonRegExCode"
print([i for i in re.split(r"(?=[A-Z])", text_cap) if i])







# 9. 
text_space = "HelloPythonWorld"
print(re.sub(r"(\w)([A-Z])", r"\1 \2", text_space))







# 10. 
text_camel = "PythonRegEx"
print(re.sub(r'(.)([A-Z])', r'\1_\2', text_camel).lower())