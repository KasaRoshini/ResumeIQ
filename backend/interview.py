def generate_questions(skills):

    questions = []

    if "Python" in skills:
        questions.append("Explain the difference between List and Tuple in Python.")
        questions.append("What are decorators in Python?")

    if "Java" in skills:
        questions.append("Explain OOP concepts in Java.")
        questions.append("What is the difference between Interface and Abstract Class?")

    if "React" in skills:
        questions.append("What are React Hooks?")
        questions.append("Explain the Virtual DOM.")

    if "SQL" in skills:
        questions.append("What is the difference between DELETE, DROP and TRUNCATE?")
        questions.append("Explain JOINs with examples.")

    if "AWS" in skills:
        questions.append("What is Amazon EC2?")
        questions.append("Difference between EC2 and Lambda.")

    if "Machine Learning" in skills:
        questions.append("Explain supervised and unsupervised learning.")
        questions.append("What is overfitting?")

    questions.append("Explain your ResumeIQ project.")
    questions.append("What challenges did you face while building this project?")

    return questions