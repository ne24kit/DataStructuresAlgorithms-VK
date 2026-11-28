def solution(graph: dict[int, list[int]]) -> bool:

    colors = {}
    for start in graph:
        if start in colors:
            continue

        colors[start] = 0
        queue = [start]
        head = 0
        while head < len(queue):
            node = queue[head]
            head += 1
            for neighbor in graph[node]:
                if neighbor not in colors:
                    colors[neighbor] = 1 - colors[node]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[node]:
                    return False

    return True


def test():
    test_data = [
        {"graph": {}, "answer": True},
        {"graph": {1: []}, "answer": True},
        {"graph": {1: [2], 2: [1, 3], 3: [2]}, "answer": True},
        {"graph": {1: [2, 4], 2: [1, 3], 3: [2, 4], 4: [1, 3]}, "answer": True},
        {"graph": {1: [2, 3], 2: [1, 3], 3: [1, 2]}, "answer": False},
        {"graph": {1: [], 2: [3], 3: [2]}, "answer": True},
        {"graph": {1: [], 2: [3, 4], 3: [2, 4], 4: [2, 3]}, "answer": False},
        {"graph": {1: [1]}, "answer": False},
    ]
    for test_info in test_data:
        graph = test_info["graph"]
        result = solution(graph)
        err_str = (
            f"\nTest failed for input: graph={graph}\n"
            f"Expected: {test_info['answer']}, but got: {result}"
        )
        assert result is test_info["answer"], err_str


def answer_on_question():
    ans = """
    В каждой компоненте начинаю с цвета 0 и через BFS даю соседям противоположный цвет.
    Цвета вдоль пути обязаны чередоваться. Если у соседей один цвет, граф содержит нечётный цикл.
    Если конфликтов нет, два цвета задают две доли графа. Время O(V + E), память O(V).
    """
    print(ans)


if __name__ == "__main__":
    test()
    answer_on_question()
