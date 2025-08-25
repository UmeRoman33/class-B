def test(lst): 
    result = {}
    for item in lst:
        result[item[0]] = item[1:]
    return result

students = [[1, 'Jeon Catro', 'V'], [2, 'Lula Powell', 'V'], [3, 'Sara Nowel', 'Vt'], [4, 'Lynne foster'], [5, 'Zach SImon' 'Vtt']]

print("\nOrignal list of lists:")
print(students)
print("\nConverted lists to a dictionary:")
print(test(students))