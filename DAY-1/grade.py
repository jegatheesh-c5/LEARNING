#Grade of Student

mark = int(input("Enter mark of Student :"))

if mark > 100 or mark < 0:
    print("Enter a valid mark")

elif mark >= 90:
    print("Grade: A")
    
elif mark >= 75:
    print("Grade: B")

elif mark >=50:
    print("Grade: C")

else:
    print("Fail")