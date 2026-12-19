#Write a function taking 3 parameters: (a_list, target, occurrence_num) that returns the index of the 1st, 2nd, or Nth occurrence of target in the list—and raises ValueError if not found!
def find_occurrence(a_list, target, occurrence_num):
    if occurrence_num < 1:
        raise ValueError("occurrence_num must be >= 1")

    count = 0
    for i in range(len(a_list)):
        if a_list[i] == target:
            count += 1
            if count == occurrence_num:
                return i

    raise ValueError("Target occurrence not found")


nums = [5, 2, 5, 8, 5, 1]
print(find_occurrence(nums, 5, 1))  # 0
print(find_occurrence(nums, 5, 2))  # 2
print(find_occurrence(nums, 5, 3))  # 4
