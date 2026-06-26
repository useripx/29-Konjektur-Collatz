def konjektur_collatz(n):
    """
    Menghasilkan urutan Collatz untuk bilangan n.
    """
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence

# Contoh penggunaan
number = int(input("Masukkan bilangan positif: "))
if number > 0:
    result = konjektur_collatz(number)
    print("Urutan Collatz untuk", number, "adalah:", result)
else:
    print("Harap masukkan bilangan positif.")
