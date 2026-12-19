import requests
import matplotlib.pyplot as plt

# 1. Get data from the API
url = "https://raw.githubusercontent.com/shravanisgit/student-data/refs/heads/main/students.json"
data = requests.get(url).json()
print(len(data), data)

# 2. Calculate average
names = [s["exam"] for s in data]
scores = [s["score"] for s in data]
average = sum(scores) / len(scores)
print("Average score:", average)

# 3. Bar chart
plt.bar(names, scores)
plt.axhline(average, color="red", linestyle="--", label="Average")
plt.title("My Exam Scores")
plt.xlabel("Exam")
plt.ylabel("Score")
plt.legend()
plt.show()