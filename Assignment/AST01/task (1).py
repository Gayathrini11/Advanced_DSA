from typing import List

def The_Great_Run(N: int, k: int, arr: List[int]) -> int:
    max_sum = 0

    for i in range(N - k + 1):
        current_sum = 0

        for j in range(i, i + k):
            current_sum += arr[j]

        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum


if __name__ == '__main__':
    N, k = map(int, input().split())
    path = list(map(int, input().split()))

    print(The_Great_Run(N, k, path))