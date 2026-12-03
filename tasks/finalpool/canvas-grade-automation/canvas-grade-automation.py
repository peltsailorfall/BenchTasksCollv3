# Canvas Grade Automation Task
# Implemented task from jl_dev branch

class CanvasGradeAutomation:
    def __init__(self):
        self.grades = []
    
    def assign_grade(self, grade):
        self.grades.append(grade)
    
    def get_grades(self):
        return self.grades
