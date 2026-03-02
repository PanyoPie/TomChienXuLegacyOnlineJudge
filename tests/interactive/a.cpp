#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef long double ld;
typedef vector<int> vi;
typedef vector<ll> vll;
typedef vector<bool> vb;
typedef pair<int, int> pii;

#define nogoilachangmaykhi cin.tie(0) -> sync_with_stdio(0); cin.exceptions(cin.failbit);
#define fi first
#define se second
#define all(x) x.begin(), x.end()
#define for_0(i, n) for (int i = 0; i < n; i++)
#define for_1(i, n) for (int i = 1; i <= n; i++)

const char SPACE = ' ';
const string END = "\n";
const double PI = 3.14159265;
const long double EPS = 1e-13;
const int MOD = 1e9 + 7;
const int MAX_N = 1e6 + 7;

template<typename X>
void print(X text) {
    cout << text << END;
}

template<typename X>
void print_debug(X text) {
    cout << "Debug: " << text << END;
}

template<typename X>
void print_debug_v(string name, X variable) {
    cout << "Debug | " << name << ": " << variable << END;
}

template<typename X, typename Y>
bool epsilon_comparision(X A, Y B) {
    return (abs((double) A - (double) B) <= EPS);
}

int a, b, c;

void solve(int a, int b, int c) {
  print(a == b && b == c ? "YES" : "NO");
}

int main() {
    nogoilachangmaykhi;

    cin >> a >> b >> c;
    solve(a, b, c);
}
