#a=4 , b=5 gibi a*b işlemlerini çarpma işlemi kullanmadan gerçekleştirecek tek satırlık python kodu
a, b = int(input("a: ")), int(input("b: ")); print(sum(a if b > 0 else -a for _ in range(abs(b))))