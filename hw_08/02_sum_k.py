def solution(nums: list[int], k: int) -> int:
    prefix_sum = [0]
    for elem in nums:
        prefix_sum.append(prefix_sum[-1] + elem)

    cnt_sum = {0: 1}
    answer = 0
    for i in range(1, len(prefix_sum)):
        current = prefix_sum[i]
        answer += cnt_sum.get(current - k, 0)
        cnt_sum[current] = cnt_sum.get(current, 0) + 1
    return answer


def test():
    test_data = [
        {"nums": [], "k": 0, "answer": 0},
        {"nums": [3], "k": 3, "answer": 1},
        {"nums": [1, 1, 1], "k": 2, "answer": 2},
        {"nums": [1, 2, 3], "k": 3, "answer": 2},
        {"nums": [0, 0, 0], "k": 0, "answer": 6},
        {"nums": [1, -1, 1, -1], "k": 0, "answer": 4},
        {"nums": [-2, 1, -1], "k": -2, "answer": 2},
        {"nums": [2, 4], "k": 3, "answer": 0},
    ]
    for test_info in test_data:
        nums = test_info["nums"].copy()
        k = test_info["k"]
        result = solution(nums, k)
        err_str = (
            f"\nTest failed for input: nums={test_info['nums']}, k={k}\n"
            f"Expected: {test_info['answer']}, but got: {result}"
        )
        assert result == test_info["answer"], err_str


def answer_on_question():
    ans = """
    Для каждой суммы s прибавляю число прошлых префиксов с суммой s - k и затем учитываю s в словаре.
    Время в среднем O(n), память O(n).
    """
    print(ans)


if __name__ == "__main__":
    test()
    answer_on_question()
