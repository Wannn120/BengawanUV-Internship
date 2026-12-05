#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

int main() {
	//N input length array and then find max using cmath library
	int N;
	cout << "panjang array: ";
	cin >> N;
	vector<int> arr(N);
	for (int i = 0; i < N; i++) {
		cout << "Masukkan elemen ke-" << i + 1 << ": ";
		cin >> arr[i];
	}
	int biggest = arr[0];
	for (int i = 1; i < N; i++) {
		biggest = max(biggest, arr[i]);
	}
	cout << "Elemen terbesar adalah: " << biggest << endl;
	return 0;
}