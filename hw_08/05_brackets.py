def solution(s: str) -> bool:
    balance_sum = 0
    for c in s:
        if c == "(":
            balance_sum += 1
        else:
            balance_sum -= 1
        if balance_sum < 0:
            return False
    
    return balance_sum == 0


def test():
    test_data = [
        {"s": "", "answer": True},
        {"s": "()", "answer": True},
        {"s": "(()())", "answer": True},
        {"s": "()(())", "answer": True},
        {"s": "(", "answer": False},
        {"s": ")", "answer": False},
        {"s": "(()", "answer": False},
        {"s": ")(", "answer": False},
        {"s": "())(()", "answer": False},
    ]
    for test_info in test_data:
        s = test_info["s"]
        result = solution(s)
        err_str = (
            f"\nTest failed for input: s={s!r}\n"
            f"Expected: {test_info['answer']}, but got: {result}"
        )
        assert result is test_info["answer"], err_str


def answer_on_question():
    ans = """
    За один проход прибавляю 1 для '(' и вычитаю 1 для ')', проверяя, что баланс нигде не падает ниже нуля и в конце равен нулю
    """
    print(ans)


if __name__ == "__main__":
    test()
    answer_on_question()
