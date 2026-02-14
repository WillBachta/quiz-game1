QUESTIONS = [
    {
        "question": "What year did the first winter Olympics take place?",
        "choices": "1900, 1924, 1948, 1896".split(", "),
        "answer": 1,
        "categories": ["sports"],
    },
]

for q in QUESTIONS:
    choice_text = "\n".join(
        [f"  {i}. {j}" for i, j in enumerate(q.get("choices"), start=1)]
    )
    print(f"{'=' * 30}\n{q.get('question')}\n{'=' * 30}\nChoices:\n{choice_text}\n")

    ans = input("Answer: ")
    is_correct = (int(ans) - 1) == q.get("answer")
    print(is_correct)
