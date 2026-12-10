# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: [Abdulhaadi Siddiqui]
# Date: [09/21/26]
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

Grades = {
    "George": [78, 86, 95, 43],
    "Maxwell": [34, 54, 23, 76],
    "Ahmed": [99, 100, 70, 88]
}

Name = input("Students name: ")

if Name in Grades:
    Scores = Grades[Name]
    Average = sum(Scores) / len(Scores)
    Highest = max(Scores)

    print("Grades:" ,Grades[Name])
    print("Highest Grade:" ,Highest)
    print("Average Grade:" ,Average)

    Above_Count = 0

    for score in Scores:
        if score > Average:
            Above_Count = Above_Count + 1
    print("Grades above Average:" ,Above_Count)
    Sorted_Scores = sorted(Scores, reverse=True)
    print("Sorted highest to lowest:", Sorted_Scores)

else:
    print(Name, "is not in the grade book.")
    Choice = input(" Would you like to add a name Y or N  ")
    if Choice.upper() == "Y":
        Scores = []
        Raw_Scores = input("Enter grades separated by commas: ")
        pieces = Raw_Scores.split(",")
        # Convert each grade from text into an integer before adding it to the score list
        for p in pieces:
            Scores.append(int(p))
        Grades[Name] = Scores
        print(Name, "added!")
        Average = sum(Scores) / len(Scores)
        Highest = max(Scores)

        print("Grades:" ,Grades[Name])
        print("Highest Grade:" ,Highest)
        print("Average Grade:" ,Average)

        Above_Count = 0

        for score in Scores:
            if score > Average:
                Above_Count = Above_Count + 1
        print("Grades above Average:" ,Above_Count)
        Sorted_Scores = sorted(Scores, reverse=True)
        print("Sorted highest to lowest:", Sorted_Scores)
    elif Choice.upper() == "N": 
        print("Gradebook closed")



   



