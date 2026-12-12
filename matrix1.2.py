import sys

power = int(sys.argv[1])
power_i = 1

gotoEnd = 0

sierra_1 = input("m1: ")
sierra_2 = input("m2: ")

a = eval(sierra_1)
b = eval(sierra_2)
        

i = 0


if gotoEnd == 0:

	while power_i < power:

		r = 0

		x = []

		while r < len(a):
			x.append([])
			r += 1
	
		if r == len(a):
			r = 0
	
		rl0 = 0
		r0 = 0
		rl1 = 0
		r1 = 0

		c = 0

		print(f"matrix power, {power_i + 1}")
	

		while c < len(a):

			while r < len(b[0]):
	
				A = 0
		
				while rl0 < len(a[r]):
		
					A += a[r0][rl0]*b[r1][rl1]			
			
					rl0 += 1
					r1 += 1
		
				x[c].append(A)
		
				rl0 -= len(a)
				r1 -= len(a)
			
				r += 1
		
				rl1 += 1
		
			print(f"{c}{x[c]}")
		
			r = 0
	
			rl1 = 0
	
			r0 += 1
	
			
			c += 1

		
		print("")
		
		i = 0
		
		while i < len(a[0]):
			b[i] = x[i]
			
			i += 1
		
		x = []
		
		power_i += 1	
	
	


else:
	print("syntax error")
