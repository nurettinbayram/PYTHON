from data import question_data
from question_model import  Question
from quiz_brain import  QuizBrain


question_bank =[]

for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    question_obj = Question(question_text, question_answer)
    question_bank.append(question_obj)

quiz_brain_obj = QuizBrain(question_bank)



while quiz_brain_obj.has_next():
    quiz_brain_obj.next_question()


    quiz_brain_obj.next_question()

print("\n" * 20)
print("Your final score is :")
print(f"Total Question : {len(quiz_brain_obj.question_list)}")
print(f"Correct Answer : {quiz_brain_obj.current_score}")
print(f"Incorrect Answer : {quiz_brain_obj.incorrect_answer}")


