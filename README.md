# Student Attendance Portal - Day 21

## How to Run - One Command
python -m venv venv
pip install -r requirements.txt
python main.py
python filter_attendance.py

## Task 1 - Python Env & GitHub Setup
- venv created, requirements.txt pinned
- Initial script handles 45000 records
- Writes output/setup_summary.json

## Task 2 - Data Structure Filtering
- Parse JSON/CSV structure, filter attendance >= 75%
- Transform to course-wise summary
- Handles empty & missing edge cases
- Writes output/summary.json with timing

## Trade-offs
- List filtering fast for 45k, for >1M use Pandas chunking
- JSON easy, CSV faster for large files

## Security Check
- No passwords in code, .env separate
