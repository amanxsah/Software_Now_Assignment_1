def prime_numbers(n):
  primes = []
  for i in range(2, n+1):
    for j in range(2, int(i ** 0.5)+1):
      if i%j == 0:
        break
    else:
      primes.append(i)
  return primes
num = int(input("Enter a number:"))
while num > 100:
  num= int(input("Please enter a number less than or equal to 100"))


prime_list = prime_numbers(num)
count =len(prime_list)
smallest_prime = min(prime_list)
largest_prime = max(prime_list)
print(prime_list)
output = f"[{', '.join(str(p) for p in prime_list)}]"
print(
    f"Prime numbers found: {output}\n"
    f"Smallest prime: {smallest_prime}\n"
    f"Largest prime: {largest_prime}\n"
    f"The sum of all primes: {sum(prime_list)}\n"
    f"Total primes found: {count}"
)