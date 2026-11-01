def findCommonElements(list1: list[int], list2: list[int]) -> list[int]:
    common = set(list1) & set(list2)
    return sorted(common)
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

print(findCommonElements(list1, list2))