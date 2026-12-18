import time, json, random
from pathlib import Path

def main():
    start = time.time()
    print("Student Attendance Portal - Day 21 Started")
    print("Python venv setup done, requirements.txt installed")

    # Input Check
    total_records = 45000
    if total_records <= 0:
        print("Error: No records")
        return

    students = []
    for i in range(total_records):
        students.append({
            "student_id": i + 1,
            "name": f"Student_{i+1}",
            "course": random.choice(['Python', 'Data Science', 'Web Dev', 'AI']),
            "attendance_percent": random.randint(30, 100),
            "status": "present"
        })

    summary = {
        "project": "Student Attendance Portal",
        "total_records": len(students),
        "setup": "venv + requirements.txt + initial script",
        "processing_time_seconds": round(time.time() - start, 2)
    }

    Path("output").mkdir(exist_ok=True)
    with open("output/setup_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(summary)

if __name__ == "__main__":
    main()
