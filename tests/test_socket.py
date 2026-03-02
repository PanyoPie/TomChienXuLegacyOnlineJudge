def S(x, n):
  r = x
  
  for i in range(2, n + 1):
    r += x**i

  return r

x = float(input("Nhap so thuc x: "))
n = int(input("Nhap so nguyen n: "))

a = S(x, n)
print("S = {:.3f}".format(a))