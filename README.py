# A.-Polycarp-and-Coins
t = int(input())
for _ in range(t):
	n = int(input())
	lst = []
	th = n // 3
	hth = (n - (th * 2))
	if th + 1 < hth:
		hth = hth - 2
		th = th + 1
	lst.append(hth)
	lst.append(th)
	print(*lst)
