# Palindrom tersten okunuşu da aynı olan kelimedir. 
# words = ["mum", "adana", "ama", "arsa"] listesinin verildiğini varsayarak, 
# listedeki palindrom kelimeleri bulan tek satırlık Python kodunu yazınız
words = ["mum", "adana", "ama", "arsa"]; print([w for w in words if w == w[::-1]])