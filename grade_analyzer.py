def process_scores(students):
    averages = {}
    for name, scores in students.items():
        avg = sum(scores) / len(scores) if scores else 0
        averages[name] = round(avg, 2)
    return averages

def classify_grades(averages):
    A_GRADE, B_GRADE, C_GRADE = 90, 75, 60
    classified = {}
    for name, avg in averages.items():
        if avg >= A_GRADE: grade = "A"
        elif avg >= B_GRADE: grade = "B"
        elif avg >= C_GRADE: grade = "C"
        else: grade = "F"
        classified[name] = (avg, grade)
    return classified

def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")
    pass_count = 0
    
    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            pass_count += 1
      
        print(f"{name:<9} | Avg: {avg:<5.2f} | Grade: {grade} | Status: {status}")
    
    total = len(classified)
    print("=" * 32)
    print(f"Total Students : {total}")
    print(f"Passed         : {pass_count}")
    print(f"Failed         : {total - pass_count}")
    return pass_count

if __name__ == "__main__":
    student_data = {
        "Alice": [85, 92, 88, 80],
        "Bob": [70, 65, 72, 43],
        "Clara": [95, 98, 100, 92]
    }

    averages_dict = process_scores(student_data)
    classified_dict = classify_grades(averages_dict)
    total_passed = generate_report(classified_dict, passing_avg=70)
