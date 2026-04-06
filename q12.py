import re
text="my name is jay"
data=re.search("jay",text)

if data:
    print("word found at position:",data.start())
else:
    print("word not found")