import os
import csv
import statistics 

def main():
    students = []
    
    with open("scores.csv")as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            students.append({
                "name": row["name"],
                "score":int(row["score"])
            })
            
    scores = [student["score"] for student in students]
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)
    
    top_student = max(students, key=lambda student: student["score"])
    bottom_student = min(students, key=lambda student: student["score"])
    
    print(f"mean: {mean_score}")
    print(f"median: {median_score}")
    print(f"Top student: {top_student['name']} with score {top_student['score']}")
    print(f"Bottom student: {bottom_student['name']} with score {bottom_student['score']}")
    
main()    