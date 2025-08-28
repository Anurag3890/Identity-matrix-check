n=int(input())
a=[list(map(int,input().split())) for _ in range(n)]
flag=all((a[i][j]==1 if i==j else a[i][j]==0) for i in range(n) for j in range(n))
print("Identity" if flag else "Not Identity")
