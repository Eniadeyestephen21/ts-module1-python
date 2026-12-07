import sys
import csv
import statistics

def get_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
    
def main():
    # check the command line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python gradebook.py students.csv")
    
    filename = sys.argv[1]
    
    students = []
    # read the csv file
    try:
        with open(filename, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            
            for row in reader:
                try:
                    score = int(row['score'])
                    
                except ValueError:
                    print(
                        f'skipping student{row["name"]}:'
                        f'score "{row["score"]}" is not a number'
                    )
                    continue
                
                students.append({
                    'name': row['name'],
                    'course': row['course'],
                    'score': score,
                    'grade': get_grade(score)
                })   
    
    except FileNotFoundError:
        sys.exit("file does not exist")
    
    #check if there are valid arguments
    if not students:
        sys.exit("no valid student scores found")
        
    # calculate statistics
    scores = [student['score'] for student in students]
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)
    
    highest_score = max(students, key=lambda student: student['score'])
    lowest_score = min(students, key=lambda student: student['score'])
    
    
    # print student report
    print(f"Students: {len(students)}")
    print(f"Mean: {mean_score}")
    print(f"Median: {median_score}")
    print(f"Highest: {highest_score['name']} ({highest_score['score']})")
    print(f"Lowest: {lowest_score['name']} ({lowest_score['score']})")
    
    # sort students from higest to lowest score
    sorted_students = sorted(
        students, key=lambda student: student['score'],
        reverse=True
    )
    # write report to txt file
    with open('report.txt', 'w') as report_file:
        report_file.write(f"students: {len(students)}\n")
        report_file.write(f"mean:{mean_score}\n")
        report_file.write(f"median:{median_score}\n")
        report_file.write(
            f"highest: {f"{highest_score['name']}"} ({highest_score['score']})\n"
        )
        report_file.write(
            f"lowest: {f"{lowest_score['name']}"} ({lowest_score['score']})\n"
        )
        # Write report to text file
    with open("report.txt", "w") as file:
        file.write("STUDENT GRADE REPORT\n")
        file.write("====================\n\n")

        for student in sorted_students:
            file.write(
                f"{student['name']} | "
                f"{student['course']} | "
                f"{student['score']} | "
                f"{student['grade']}\n"
            )

        file.write("\nCLASS SUMMARY\n")
        file.write(f"Students: {len(students)}\n")
        file.write(f"Mean: {mean_score}\n")
        file.write(f"Median: {median_score}\n")
        file.write(
            f"Highest: {highest_score['name']} ({highest_score['score']})\n"
        )
        file.write(
            f"Lowest: {lowest_score['name']} ({lowest_score['score']})\n"
        )

    print("Report saved to report.txt")


main()                            