# TODO Найдите количество книг, которое можно разместить на дискете
vol_mb=1.44
num_str=100
num_ok=50
num_smv=25
odn_b=4
vol_b=vol_mb*1024**2
num_kng=int(vol_b//(odn_b*num_smv*num_ok*num_str))
print("Количество книг, помещающихся на дискету:", num_kng)
