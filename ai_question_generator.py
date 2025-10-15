import openai

# Set your OpenAI API key here
openai.api_key = "YOUR_OPENAI_API_KEY"

def generate_questions(context, n_questions=5):
    prompt = (
        f"Generate {n_questions} unique and thought-provoking questions based on the following text or topic:\n\n"
        f"{context}\n\nQuestions:"
    )

    response = openai.Completion.create(
        engine="text-davinci-003",  # Or "gpt-3.5-turbo-instruct" if available
        prompt=prompt,
        max_tokens=512,
        temperature=0.7,
        n=1,
        stop=None,
    )

    questions = response.choices[0].text.strip()
    return questions

if __name__ == "__main__":
    context = input("Enter a topic or paste some context: ")
    n = int(input("How many questions? "))
    print("\nGenerating questions...\n")
    print(generate_questions(context, n))