
class QuizBrain:
    def __init__(self, list_of_question_obj):
        self.list_of_question_obj = list_of_question_obj
        self.question_index = 0
        self.obj = None
        self.score = 0

    def next_question(self):
        print("-" * 100)
        self.obj = self.list_of_question_obj[self.question_index]
        print(self.obj.question_txt)
        for option in self.obj.incorrect_answer:
            print("-> " + option)
        self.question_index +=1
        print("-"*100)



    def check_answer(self):
        customer_answer = input("What is your answer?  ")
        print("Correct answer is : " + "\"" + self.obj.correct_answer + "\"")
        if self.obj.correct_answer.lower() == customer_answer.lower():
            print("The answer is correct!")
            self.score +=1
        else:
            print("The answer is wrong!!!")

