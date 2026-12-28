def run_quiz():
    questions = [
        {
            "question" : "What is the capital of india ? ",
            "options" : ["A) Delhi", "B) Mumbai", "C) Patna", "D) Singapure"],
            "answer" : "A) Delhi"
        },
        
        {
            "question" : "What is the capital of USA ? ",
            "options" : ["A) New York", "B) Washington DC", "C) Los Angeles", "D) Chicago"],    
            "answer" : "B) Washington DC"
        },
        
        {
            "question" : "What is the capital of UK ? ",
            "options" : ["A) London", "B) Manchester", "C) Birmingham", "D) Liverpool"],
            "answer" : "A) London"
        },
        
        {
            "question" : "What is the capital of France ? ",
            "options" : ["A) Paris", "B) Lyon", "C) Marseille", "D) Toulouse"],
            "answer" : "A) Paris"
        },
        
        {
            "question" : "What is the capital of Germany ? ",
            "options" : ["A) Berlin", "B) Munich", "C) Frankfurt", "D) Hamburg"],
            "answer" : "A) Berlin"
        },
        
        {
            "question" : "What is the capital of Italy ? ",
            "options" : ["A) Rome", "B) Milan", "C) Naples", "D) Turin"],
            "answer" : "A) Rome"
        },
        
        {
            "question" : "What is the capital of Spain ? ",
            "options" : ["A) Madrid", "B) Barcelona", "C) Valencia", "D) Seville"],
            "answer" : "A) Madrid"
        },
        
        {
            "question" : "What is the capital of Russia ? ",
            "options" : ["A) Moscow", "B) Saint Petersburg", "C) Novosibirsk", "D) Yekaterinburg"],
            "answer" : "A) Moscow"
        },
        
        {
            "question" : "What is the capital of Japan ? ",
            "options" : ["A) Tokyo", "B) Osaka", "C) Kyoto", "D) Hiroshima"],
            "answer" : "A) Tokyo"
        },
        
        {
            "question" : "What is the capital of Australia ? ",
            "options" : ["A) Canberra", "B) Sydney", "C) Melbourne", "D) Brisbane"],
            "answer" : "A) Canberra"
        }   
    ]

    score = 0
    
    for index, question in enumerate(questions):
        print(f"Question {index + 1}: {question['question']}")
        for option in question['options']:
            print(option)
        
        user_answer = input("Enter your answer (A/B/C/D): ").strip().upper()
        
        if user_answer == question['answer'][0]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {question['answer']}\n")

    print(f"Quiz completed! Your score is: {score}/{len(questions)}")

run_quiz()