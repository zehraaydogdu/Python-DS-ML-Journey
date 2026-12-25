# x=[0, 3, 5, 7, 10] gibi bir girdi listesindeki sayıları 
# [0.0, 0.3, 0.5, 0.7, 1.0] şeklinde {0-1} aralığına ölçekleyecek tek satırlık Python kodunu yazınız

x=[0, 3, 5, 7, 10]; print([(i - min(x)) / (max(x) - min(x)) for i in x])