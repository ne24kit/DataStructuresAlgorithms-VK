def solution(nums: list[int]) -> int:
    prefix_sum = [0] * (len(nums) + 1)
    for i in range(0, len(nums)):
        if nums[i] == 0:
            prefix_sum[i + 1] = prefix_sum[i] - 1
        if nums[i] == 1:
            prefix_sum[i + 1] = prefix_sum[i] + 1
    prefix_sum_dict = {}
    max_len = 0
    for i in range(len(prefix_sum)):
        curr_sum = prefix_sum[i]
        if curr_sum not in prefix_sum_dict:
            prefix_sum_dict[curr_sum] = i
        elif curr_sum in prefix_sum_dict:
            first_idx = prefix_sum_dict[curr_sum]
            max_len = max(max_len, i - first_idx)
            
    return max_len


def test():
    test_data = [
        {"nums": [], "answer": 0},
        {"nums": [0, 0, 0], "answer": 0},
        {"nums": [1, 1, 1], "answer": 0},
        {"nums": [0, 1], "answer": 2},
        {"nums": [0, 1, 0], "answer": 2},
        {"nums": [0, 1, 0, 1, 0, 1], "answer": 6},
        {"nums": [0, 0, 0, 1, 1], "answer": 4},
        {"nums": [1, 1, 0, 0, 1, 1], "answer": 4},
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
    Считаю нули за -1, поэтому при повторе суммы между позициями поровну нулей и единиц,
    а первый индекс этой суммы даёт максимальную длину для текущей позиции.
    O(n)
    """
    print(ans)


if __name__ == "__main__":
    test()
    answer_on_question()
