import re
text="my name is jay. i am a backend developer"
data=re.match("jay",text)

if data:
    print("data match ")
else:
    print("data not match")