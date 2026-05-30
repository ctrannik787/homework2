def compute_average_scores(scores):
    if not scores:
        return tuple()
    res = []
    for student_scores in zip(*scores):
        res.append(sum(student_scores) / len(student_scores))
    return tuple(res)

def main():
    n, x = map(int, input().split())
    scores = [tuple(map(float, input().split())) for _ in range(x)]
    avgs = compute_average_scores(scores)
    for v in avgs:
        print(f"{v:.1f}")

if __name__ == '__main__':
    main()
