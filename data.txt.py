try:
 x=10/0
except  ZeroDivisionError:
  print("x cannot divide by zero")
finally:
 print("done")
