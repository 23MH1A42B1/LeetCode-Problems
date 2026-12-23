class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        unable = 0
        
        while students and unable < len(students):
            if students[0] == sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
                unable = 0
            else:
                students.append(students.pop(0))
                unable += 1
                
        return len(students)