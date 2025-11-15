from QuestionList import QuestionList
from QuestionModel import QuestionModel
from QuizBrain import QuizBrain


question_list = []

for question in QuestionList:
    question_text = question["question"]
    correct_answer = question["correct_answer"]
    incorrect_answer_list = question["incorrect_answers"]
    question_model_obj = QuestionModel(question_text,correct_answer, incorrect_answer_list)
    question_list.append(question_model_obj)


quiz_brain = QuizBrain(question_list)

while quiz_brain.question_index < len(question_list):
    quiz_brain.next_question()
    quiz_brain.check_answer()

print("\n"*20)
print(f"Final score is {quiz_brain.score} / {len(question_list)}")

