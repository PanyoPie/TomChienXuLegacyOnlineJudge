Viết chương trình cho phép nhập vào hai số nguyên ~a~ và ~b~.

Tính và in ra:
- Tổng ~a + b~
- Hiệu ~a - b~
- Tích ~a \times b~
- Thương ~\dfrac{a}{b}~.
- Đồng dư thức ~a \mod b~.

## Input Specification
- Hai số nguyên ~a~ và ~b~ cách nhau bởi khoảng trắng.

## Output Specification
- Bốn giá trị tương ứng của bốn phép toán. Mỗi giá trị trên một dòng:
  - Dòng ~1~: Kết quả của ~a + b~;
  - Dòng ~2~: Kết quả của ~a - b~;
  - Dòng ~3~: Kết quả của  ~a \times b~;
  - Dòng ~4~: Kết quả của ~\dfrac{a}{b}~;
  - Dòng ~5~: Kết quả của ~a \mod b~.
- Nếu phép chia không thực hiện được thì in kết quả là `ERROR`.
- Kết quả phép chia làm tròn tới chữ số thập phân thứ ~2~.

## Hướng dẫn
- Trong C, để làm tròn giá trị `value` tới chữ số thập phân thứ ~2~, hãy sử dụng `printf("%.2f", value);`
- Trong C++, để làm tròn giá trị `value` tới chữ số thập phân thứ ~2~, hãy sử dụng `cout << fixed << setprecision(2) << value;`
- Trong Java, để làm tròn giá trị `value` tới chữ số thập phân thứ ~2~, hãy sử dụng `System.out.printf("%.2f", value);`
- Trong Python, để làm tròn tới `value` tới chữ số thập phân thứ ~2~, hãy sử dụng `print("{:.2f}".format(value))`

## Limitations
- ~|a|, |b| \le 100~.

## Sample Case(s)

### Input #1:
```
5 2
```

### Output #1:
```
7
3
10
2.50
1
```

### Input #2:
```
1 0
```

### Output #2:
```
1
1
0
ERROR
ERROR
```