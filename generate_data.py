import json
import os
import random

categories = ["python", "java", "flutter", "kotlin", "c_programming"]
difficulties = ["Beginner", "Intermediate", "Advanced"]

def generate_questions(category):
    questions = []
    for i in range(1, 51):
        difficulty = random.choice(difficulties)
        correct = random.choice(["A", "B", "C", "D"])
        
        q = {
            "id": f"{category}_{i}",
            "category": category,
            "difficulty": difficulty,
            "question": f"Sample {category.title()} Question {i}: What is the purpose of this concept?",
            "optionA": f"Option A for {category} Q{i}",
            "optionB": f"Option B for {category} Q{i}",
            "optionC": f"Option C for {category} Q{i}",
            "optionD": f"Option D for {category} Q{i}",
            "correctAnswer": correct,
            "explanation": f"Explanation for Q{i}: The correct answer is {correct} because it follows the rules of {category}."
        }
        questions.append(q)
    return questions

def main():
    base_dir = os.path.join("quiz_master", "assets", "data")
    os.makedirs(base_dir, exist_ok=True)
    
    # Also create other asset directories
    os.makedirs(os.path.join("quiz_master", "assets", "animations"), exist_ok=True)
    os.makedirs(os.path.join("quiz_master", "assets", "images"), exist_ok=True)
    os.makedirs(os.path.join("quiz_master", "assets", "icons"), exist_ok=True)
    os.makedirs(os.path.join("quiz_master", "assets", "sounds"), exist_ok=True)
    
    for cat in categories:
        data = generate_questions(cat)
        filepath = os.path.join(base_dir, f"{cat}.json")
        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
        print(f"Generated {filepath}")

if __name__ == "__main__":
    main()
