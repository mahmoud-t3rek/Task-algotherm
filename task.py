import json 
def MERGE(A, p, q, r):
    n1 = q - p + 1
    n2 = r - q

    L = [None] * (n1 + 2)
   
    R = [None] * (n2 + 2)

  
    for i in range(1, n1 + 1):
        L[i] = A[p + i - 1]

    for j in range(1, n2 + 1):
        R[j] = A[q + j]


    L[n1 + 1] = {"gpa": float("inf")}
    R[n2 + 1] = {"gpa": float("inf")}

    i = 1
    j = 1


    for k in range(p, r + 1):
        if L[i]["gpa"] <= R[j]["gpa"]:
            A[k] = L[i]
            i += 1
        else:
            A[k] = R[j]
            j += 1
def MERGE_SORT(A, p, r):
    if p < r:
        q = (p + r) // 2
        MERGE_SORT(A, p, q)
        MERGE_SORT(A, q + 1, r)
        MERGE(A, p, q, r)



with open("student.json", "r") as f:
    students = json.load(f)



MERGE_SORT(students, 0, len(students) - 1)

top_5 = students[-5:]     
top_5.reverse()           

#read top 5 students
for s in top_5:
    print(s)

