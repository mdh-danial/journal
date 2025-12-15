# Project Name
CLI Journal

## Description
To be used as a personal notebook or diary and entries will be stored in a .txt file, which will be created upon first entry. Automatically creates a password.txt upon running program for the first time. Journal entries will be stored in a separate txt file and organised by date 

## Features
- Add entry
- Guiding questions when adding entry
- View entry
- Delete entry
- Edit entry
- Reset password

## Installation
```bash
git clone https://github.com/mdh-danial/journal.git
cd cli_journal
pip install -r requirements.txt
python journal.py 
```

## What I Learned
I used ChatGPT to ask questions regarding what functionalities to implement, but never directly use it to write code 
for me. I also asked ChatGPT to give me summaries of the documentation for random, and datetime libraries. This allowed me to learn a lot of new things:
1) datetime.datetime.now() which simply means to obtain the current time now.
2) .strftime() which allows me to choose the string format of a datetime
3) .strptime() which allows me to convert a given string into a datetime object, provided the string is in the correct
   format
4) I learned about .splitlines() where each line in a triple quotation is a string on its own
5) I learned that random.choice() randomly selects an element from a list
