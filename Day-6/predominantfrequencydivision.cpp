/**
 *    author:  lastlife
 **/
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
using namespace __gnu_pbds;

using namespace std;

template <typename T>
using ordered_set = tree<
    T,
    null_type,
    less<T>,
    rb_tree_tag,
    tree_order_statistics_node_update>;

#ifndef ONLINE_JUDGE
#define debug(...)                             \
    do                                         \
    {                                          \
        cout << "[" << #__VA_ARGS__ << "] = "; \
        _print(__VA_ARGS__);                   \
        cout << '\n';                          \
    } while (0)
#define debugv(v)                    \
    do                               \
    {                                \
        cout << "[" << #v << "] = "; \
        for (auto i : v)             \
            cout << i << ' ';        \
        cout << '\n';                \
    } while (0)
#else
#define debug(...)
#define debugv(v)
#endif

template <typename T>
void _print(const T &x) { cout << x; }
template <typename T, typename... V>
void _print(const T &t, const V &...v)
{
    cout << t;
    if (sizeof...(v))
        cout << ", ";
    _print(v...);
}

template <typename... T>
void show(const T &...args)
{
    _print(args...);
    cout << '\n';
}

template <typename T>
void showv(const T &v)
{
    for (auto i : v)
        cout << i << ' ';
    cout << '\n';
}

#define mint 1000000007
#define ll long long
#define yes cout << "YES\n"
#define no cout << "NO\n"

class Fenwick
{
    vector<ll> fenwick;
    int N;

public:
    Fenwick(int n)
    {
        fenwick.resize(n + 1);
        N = n + 1;
    }

    void update(int idx, int val)
    {
        while (idx < N)
        {
            fenwick[idx] += val;
            idx = idx + (idx & -idx);
        }
    }

    ll query(int r)
    {
        ll ans = 0;
        while (r > 0)
        {
            ans += fenwick[r];
            r = r & (r - 1);
        }
        return ans;
    }

    ll lower_bound(int key)
    {
        int idx = 0;
        ll checkSum = 0;
        for (int pow = log2(N - 1); pow > -1; pow--)
        {
            if (idx + (1 << pow) < N && checkSum + fenwick[idx + (1 << pow)] < key)
            {
                idx += (1 << pow);
                checkSum += fenwick[idx];
            }
        }
        return idx + 1;
    }
};

class disjointUnionSet
{
    vector<int> rank, parent, size;

public:
    disjointUnionSet(int n)
    {
        rank.resize(n + 1, 0);
        parent.resize(n + 1);
        size.resize(n + 1, 1);
        iota(parent.begin(), parent.end(), 0);
    }

    int findUPar(int node)
    {
        if (node == parent[node])
        {
            return node;
        }
        return parent[node] = findUPar(parent[node]);
    }

    void unionBysize(int u, int v)
    {
        int ultp_u = findUPar(u), ultp_v = findUPar(v);
        if (ultp_u == ultp_v)
        {
            return;
        }
        if (size[ultp_u] < size[ultp_v])
        {
            parent[ultp_u] = ultp_v;
            size[ultp_v] += size[ultp_u];
        }
        else if (size[ultp_u] > size[ultp_v])
        {
            parent[ultp_v] = ultp_u;
            size[ultp_u] += size[ultp_v];
        }
        else
        {
            parent[ultp_v] = ultp_u;
            size[ultp_u] += size[ultp_v];
        }
    }

    void unionByRank(int u, int v)
    {
        int ultp_u = findUPar(u), ultp_v = findUPar(v);
        if (ultp_u == ultp_v)
        {
            return;
        }
        if (rank[ultp_u] < rank[ultp_v])
        {
            parent[ultp_u] = ultp_v;
        }
        else if (rank[ultp_u] > rank[ultp_v])
        {
            parent[ultp_v] = ultp_u;
        }
        else
        {
            parent[ultp_v] = ultp_u;
            rank[ultp_u]++;
        }
    }
};

vector<int> sieve(int n)
{
    vector<int> spf(n + 1, 0);
    spf[0] = spf[1] = -1;
    for (int i = 2; i * i <= n; i++)
    {
        for (int j = i * i; j <= n; j += i)
        {
            if (spf[j] == 0)
                spf[j] = i;
        }
    }
    return spf;
}

ll power(ll a, ll b, ll m = mint)
{
    ll res = 1;
    a %= m;
    while (b > 0)
    {
        if (b & 1)
            res = (res * a) % m;
        a = (a * a) % m;
        b >>= 1;
    }
    return res;
}

ll sumn(ll n)
{
    if (n & 1)
    {
        return ((n + 1) / 2) * n;
    }
    return (n / 2) * (n + 1);
}

/*
Notes:
the number of elements greater than i is at most half of the part

part-3 is always valid
*/

void yvl()
{

    int n; cin>>n;
    vector<int>v(n);
    for(auto &i : v)cin>>i;
    int len = 0 , i = 0 ,counter = 0 , flag = 0;
    // part 1
    for( ; i < n ; i++){
        len++;
        if(v[i]>1){
            counter++;
        }
        if(counter <= len/2){
            flag = 1;
            for(i = i+1; i < n ; i++){
                if(v[i]==3 and counter+1<=(len+1)/2){
                    counter++;
                    len++;
                }
                break;
            }
            break;
        }
    }

    // part 2
    for( len = 0 , counter = 0 ; i < n-1 ; i++){
        len++;
        if(v[i]>2){
            counter++;
        }
        if(counter<=len/2){
            if(flag){
                yes;
                return;
            }
            break;
        }
    }
    no;



}

int main()
{
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    const auto begin = chrono::high_resolution_clock::now();

    int tt = 1;
    cin >> tt;
    while (tt--)
        yvl();

    const auto end = chrono::high_resolution_clock::now();
    const auto elapsed = chrono::duration_cast<chrono::nanoseconds>(end - begin);
    // cerr << fixed << setprecision(10) << "Time measured: " << static_cast<double>(elapsed.count()) * 1e-9 << " seconds.\n";

    return 0;
}