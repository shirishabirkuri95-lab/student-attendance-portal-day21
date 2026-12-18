import time, json, random
from pathlib import Path

def filter_students(students):
    # Input Checks - Edge Cases
    if not students:
        return [], []
    
    # Filter Logic - 75% paina unte Eligible
    eligible = [s for s in students if s["attendance_percent"] >= 75]
    not_eligible = [s for s in students if s["attendance_percent"] < 75]
    return eligible, not_eligible

def main():
    start = time.time()
    # 45,000 Records - JSON laaga create cheyadam
    students = []
    for i in range(45000):
        students.append({
            "student_id": i + 1,
            "course": random.choice(['Python', 'Data Science', 'Web Dev', 'AI']),
            "attendance_percent": random.randint(30, 100)
        })

    eligible, not_eligible = filter_students(students)

    # Transform - Course wise summary
    by_course = {}
    for s in eligible:
        by_course[s["course"]] = by_course.get(s["course"], 0) + 1

    summary = {
        "total_records": len(students),
        "eligible_students": len(eligible),
        "not_eligible_students": len(not_eligible),
        "eligible_percentage": round(len(eligible) / len(students) * 100, 2),
        "by_course_eligible": by_course,
        "processing_time_seconds": round(time.time() - start, 2)
    }

    Path("output").mkdir(exist_ok=True)
    with open("output/summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(summary)

if __name__ == "__main__":
    main()
