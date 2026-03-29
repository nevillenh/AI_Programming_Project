def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello there! How may I help you today?"

    elif "course" in user_input:
        return "We offer courses in IT, Business, and Engineering."

    elif "fees" in user_input:
        return "Fees depend on the course. Please check the finance office."

    elif "exam" in user_input:
        return "Exams are held at the end of each semester."

    elif "lecturer" in user_input:
        return "Each course has assigned lecturers. Check your timetable."

    elif "bye" in user_input:
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I didn't understand that. Please ask something else."