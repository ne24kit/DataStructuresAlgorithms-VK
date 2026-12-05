def solution(nums: list[int]) -> int:
    # пойду через предлагаемый бин поиск
    # потому что не вижу прикола в том чтоб исопльзовать префиксные суммы
    # если я их все равно построю за O(n)
    l = 0
    r = len(nums) - 1
    while l < r:
        m = (l + r) // 2 
        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    return r


def test():
    test_data = [
        {"nums": [7], "answer": 0},
        {"nums": [1, 2, 3, 4], "answer": 0},
        {"nums": [2, 1], "answer": 1},
        {"nums": [5, 1, 2, 3, 4], "answer": 1},
        {"nums": [4, 5, 1, 2, 3], "answer": 2},
        {"nums": [2, 3, 4, 5, 1], "answer": 4},
        {"nums": [-1, 0, 3, -8, -5], "answer": 3},
    ]
    for test_info in test_data:
        nums = test_info["nums"].copy()
        result = solution(nums)
        err_str = (
            f"\nTest failed for input: nums={test_info['nums']}\n"
            f"Expected: {test_info['answer']}, but got: {result}"
        )
        assert result == test_info["answer"], err_str


def answer_on_question():
    ans = """
    В массиве без повторов при nums[m] > nums[r] ищу минимум правее m, иначе оставляю отрезок [l, m],
    поэтому нахожу индекс за O(log n) времени и O(1) памяти.
    """
    print(ans)


if __name__ == "__main__":
    test()
    answer_on_question()
