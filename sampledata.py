import pandas as pd
#scale 1:100,000
User={'name':['Samay Raina','Lara Raj','Suniel CHetti','Dr. S jaishankar','Rajpal Yadav','Aditya','Lamo',['Lakshita']],
      'Follower':[["Aditya", "Nora", "Mateo", "Isha", "Ryan", "Ananya", "William", "Saanvi", "Lucas", "Zara",
    "Julian", "Aaliyah", "Gabriel", "Fatima", "Isaac", "Layton", "Kavya", "Reyansh", "Jasper", "Kiara",
    "Ivy", "Arjun", "Lara Raj", "Ella", "Rohan", "Sofia", "Ethan", "Maya", "Noelle", "Dylan",
    "Priya", "Caleb", "Aarohi", "Miles", "Leah", "Finn", "Nisha", "Omar", "Alina", "Zayn",
    "Meera", "Kian", "Sophie", "Vihaan", "Isla", "Nolan", "Elena", "Rafael", "Tara", "Arthur",
    "Cleo", "Yusuf", "Amara", "Riley", "Ibrahim", "Clara", "Anaya", "Evan", "Tanish", "Lara",
    "Ariana", "Kai", "Simran", "Jonah", "Tanishka", "Owen", "Mila", "Aadhya", "Jayden", "Aria",
    "Reva", "Luca"
],
[ "Aarav", "Liam", "Sophia", "Olivia", "Noah", "Emma", "Isabella", "Ethan", "Mia", "Lucas",
    "Amelia", "Lamo", "Harper", "Elijah", "Samay Raina", "Charlotte", "Logan", "Abigail", "Mason", "Ella",
    "Aiden", "Scarlett", "James", "Aria", "Alexander", "Layla", "Daniel", "Zoe", "Henry", "Nora",
    "David", "Chloe", "Michael", "Grace", "Samuel", "Avery", "Leo", "Hannah", "Jack", "Luna",
    "Owen", "Riley", "Jacob", "Eleanor", "Sebastian", "Ellie", "Caleb", "Lily", "Matthew"
],
    [ "Sofia", "Arnav", "Levi", "Nina", "Kartik", "Aurora", "Elias", "Meera", "Hudson", "Tanya",
    "Riya", "Declan", "Sahil", "Freya", "Ryder", "Ira", "Aniket", "Gianna", "Aria", "Milo",
    "Siddharth", "Rajpal Yadav", "Vihaan", "Nadia", "Ishaan", "Hazel", "Emilia", "Ritik", "Stella", "Ayaan",
    "Chirag", "Penelope", "Danish", "Clara", "Hitesh", "Ruby", "Farhan", "Eva", "Manav", "Juliette",
    "Kabir", "Liam", "Aarushi", "Noelle", "Vivaan", "Isabella", "Tanvi", "Ethan", "Anvi", "Luca",
    "Myra", "Leo", "Aisha", "Zain"
],
[    "Aarav", "Maya", "Rohan", "Isla", "Arjun", "Nora", "Ethan", "Kiara",
    "Leo", "Saanvi", "Owen", "Zoya", "Ishaan", "Clara", "Advik", "Lara",
    "Ryan", "Anaya", "Kabir", "Tara", "Kian", "Aadhya", "Nathan", "Amira",
    "Reyansh", "Mila", "Vihaan", "Layla", "Aaron", "Sara", "Riya", "Lucas"
],
["Aarav", "Isabella", "Noah", "Ananya", "Liam", "Sofia", "Ethan", "Aadhya", "Oliver", "Maya",
    "Lucas", "Suniel ChettI", "Emma", "Reyansh", "Mila", "Zara", "Arjun", "Amelia", "Vihaan", "Layla",
    "Elijah", "Saanvi", "Benjamin", "Aarohi", "Leah", "Aria", "Owen", "Tanish", "Nora", "Kabir",
    "Eva", "Caleb", "Kiara", "Jayden", "Aarushi", "Rohan", "Aarav", "Aanya", "Nathan", "Clara",
    "Evelyn", "Riya", "Julian", "Lara", "Daniel", "Ira", "Charlotte", "Kian", "Nisha", "Ryan",
    "Aisha", "Zain", "Maya", "Nora", "Aria", "Reva", "Leo"],
['Himanshu'],['Himanshu','Lara Raj'],['Mishti','Harshita','Lamo']]}

df = pd.DataFrame(User)
print(df)