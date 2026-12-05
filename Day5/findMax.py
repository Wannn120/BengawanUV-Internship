def main() -> None:
	N = int(input())
	arr = list(map(int, input().split()))
	biggest = 0
	for i in range(N):
		if arr[i] > biggest:
			biggest = arr[i]
	print(f"{biggest}")

if __name__ == "__main__":
	main()