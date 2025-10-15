class InvalidScore(Exception):
    pass
def grade(student_score):
    match student_score:
        case student_score if student_score >= 70 and student_score <=100:
            print("excellent")
        case student_score if student_score >= 50 and student_score <= 60:
            print("good")
        case student_score if student_score <= 30 :
            print("fail")
grade(70)
