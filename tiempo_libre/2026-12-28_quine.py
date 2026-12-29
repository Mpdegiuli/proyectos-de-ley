# quine.py: la misma cinta, dos veces. `s` se usa una vez como molde (interpretada) y otra como texto (copiada con %r).
s = '# quine.py: la misma cinta, dos veces. `s` se usa una vez como molde (interpretada) y otra como texto (copiada con %%r).\ns = %r\nprint(s %% s, end="")\n'
print(s % s, end="")
