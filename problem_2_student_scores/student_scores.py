"""Fetch student scores from the local API, calculate the average, and draw an SVG chart."""

import json
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
API_URL = "http://127.0.0.1:8765/students"
CHART_PATH = BASE_DIR / "scores_chart.svg"


def get_students(api_url=API_URL):
    request = urllib.request.Request(api_url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=5) as response:
        students = json.loads(response.read().decode("utf-8"))
    if not isinstance(students, list) or not students:
        raise ValueError("The API returned no student records.")
    for student in students:
        if not isinstance(student.get("name"), str) or not isinstance(student.get("score"), (int, float)):
            raise ValueError("Each student must have a name and numeric score.")
        if not 0 <= student["score"] <= 100:
            raise ValueError(f"Invalid score for {student['name']}: score must be between 0 and 100.")
    return students


def calculate_average(students):
    return sum(student["score"] for student in students) / len(students)


def create_bar_chart(students, output_path=CHART_PATH):
    """Create a self-contained SVG bar chart using only the standard library."""
    width, height = 800, 460
    left, top, chart_width, chart_height = 90, 55, 660, 300
    bar_gap = 18
    bar_width = (chart_width - bar_gap * (len(students) - 1)) / len(students)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="400" y="30" text-anchor="middle" font-family="Arial" font-size="22" font-weight="bold" fill="#222">Student Scores</text>',
    ]
    for tick in range(0, 101, 20):
        y = top + chart_height - (tick / 100) * chart_height
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + chart_width}" y2="{y:.1f}" stroke="#dddddd"/>')
        parts.append(f'<text x="{left - 12}" y="{y + 5:.1f}" text-anchor="end" font-family="Arial" font-size="13" fill="#444">{tick}</text>')
    for index, student in enumerate(students):
        x = left + index * (bar_width + bar_gap)
        bar_height = student["score"] / 100 * chart_height
        y = top + chart_height - bar_height
        safe_name = (student["name"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" rx="5" fill="#4f81bd"/>')
        parts.append(f'<text x="{x + bar_width / 2:.1f}" y="{y - 8:.1f}" text-anchor="middle" font-family="Arial" font-size="13" fill="#222">{student["score"]}</text>')
        parts.append(f'<text x="{x + bar_width / 2:.1f}" y="{top + chart_height + 24}" text-anchor="middle" font-family="Arial" font-size="13" fill="#333">{safe_name}</text>')
    parts.append(f'<text x="{width / 2}" y="{height - 25}" text-anchor="middle" font-family="Arial" font-size="14" fill="#333">Student</text>')
    parts.append('</svg>')
    Path(output_path).write_text("\n".join(parts), encoding="utf-8")
    return output_path


def main():
    students = get_students()
    average = calculate_average(students)
    print("Student Scores")
    print("-" * 35)
    for student in students:
        print(f"{student['name']}: {student['score']}")
    print(f"\nAverage score: {average:.2f}")
    chart = create_bar_chart(students)
    print(f"Bar chart created: {chart}")


if __name__ == "__main__":
    try:
        main()
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)
