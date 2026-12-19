from pathlib import Path

import matplotlib.pyplot as plt
import requests


API_URL = "http://127.0.0.1:8000/students"


def main():
    response = requests.get(API_URL, timeout=10)
    students = response.json()

    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    average = sum(scores) / len(scores)
    print(f"Average score: {average:.2f}")

    plt.bar(names, scores)
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.2f}")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.xticks(rotation=90)
    plt.legend()
    plt.tight_layout()
    plt.savefig(Path(__file__).with_name("student_scores.png"))
    plt.show()


if __name__ == "__main__":
    main()
