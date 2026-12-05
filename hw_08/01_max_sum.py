def solution(arr: list[int], k: int) -> int:
    # хотя для меня это просто cum sum
    prefix_sum = [0]
    for elem in arr:
        prefix_sum.append(prefix_sum[-1] + elem)
    max_sum = prefix_sum[k] - prefix_sum[0]
    for l in range(len(arr) - k + 1):
        curr_max_sum = prefix_sum[l + k] - prefix_sum[l]
        if max_sum < curr_max_sum:
            max_sum = curr_max_sum

    return max_sum


def test():
    test_data = [
        {"arr": [5], "k": 1, "answer": 5},
        {"arr": [-4, 7, 2], "k": 1, "answer": 7},
        {"arr": [3, -5, 4], "k": 3, "answer": 2},
        {"arr": [8, 7, -4, 1], "k": 2, "answer": 15},
        {"arr": [2, -3, 5, 4, -1], "k": 2, "answer": 9},
        {"arr": [3, -6, 4, 8], "k": 2, "answer": 12},
        {"arr": [-8, -3, -5, -2], "k": 2, "answer": -7},
    ]
    for test_info in test_data:
        arr = test_info["arr"].copy()
        k = test_info["k"]
        result = solution(arr, k)
        err_str = (
            f"\nTest failed for input: arr={test_info['arr']}, k={k}\n"
            f"Expected: {test_info['answer']}, but got: {result}"
        )
        assert result == test_info["answer"], err_str


def answer_on_question():
    ans = """
    Сумму подмассива считаю за O(1) как разность двух префиксных сумм.
    """
    print(ans)


if __name__ == "__main__":
    test()
    answer_on_question()
