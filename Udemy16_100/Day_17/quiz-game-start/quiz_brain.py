class QuizBrain:
    def __init__(self, question_bank):
        """Constructor get list of question object."""
        self.question_list = question_bank
        self.question_number = 0
        self.current_score=0
        self.incorrect_answer = 0

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number +=1
        user_answer = input(f"Q.{self.question_number} : {current_question.question} (True/False)?  ")
        self.check_answer(user_answer, current_question.answer)


    def check_answer(self, user_ans, current_ans):
        if user_ans.lower() == current_ans.lower():
            print("You got it right!")
            self.current_score+=1
        else:
            print("That's wrong")
            self.incorrect_answer+=1
        print(f"The correct answer was : {current_ans}")
        print(f"The correct score is : {self.current_score}/{self.question_number}")
        print("\n")

    def has_next(self):
        return self.question_number < len(self.question_list)

