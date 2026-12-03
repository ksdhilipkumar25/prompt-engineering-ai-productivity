# Prompt Engineering & AI Productivity
# Module 02

# Zero-shot prompting
zero_shot_prompt = "Classify this sentence as Positive or Negative."

print("ZERO-SHOT PROMPT")
print(zero_shot_prompt)
print()

# Few-shot prompting
examples = [
    ("I love this product.", "Positive"),
    ("This product is terrible.", "Negative"),
    ("The product is excellent.", "Positive")
]

print("FEW-SHOT EXAMPLES")
for sentence, label in examples:
    print(sentence, "->", label)

print()

# AI Productivity Toolkit
toolkit = {
    "Summarization": "Summarize the following text in 5 bullet points.",
    "Classification": "Classify the following text into suitable categories.",
    "Email": "Write a professional email about the following topic.",
    "Resume": "Improve the following resume description.",
    "Coding": "Explain and improve the following Python code.",
    "Research": "Research the topic and provide key points."
}

print("AI PRODUCTIVITY TOOLKIT")
for name, prompt in toolkit.items():
    print(name + ":")
    print(prompt)
    print()
