# https://adventofcode.com/2026/day/1


with open('/Users/sh/Documents/Python_Projects/Advent_of_Code_2026/Day_01_input.txt') as f: 
#with open('Day_01_input.txt') as f: 
   data = [int(line) for line in f.read().splitlines() if line.strip()]


#data = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
#print(data)

####################
## PART I:
####################

# using dictionary but no extra libraries
x = {}
for number in data:
   if number in x:  
      x[number] = x[number]+1
   else:
      x[number] = 1

#top = list[dict(sorted(x.items(), key=lambda item: item[1], reverse=True))]
top = list(sorted(x.items(), key=lambda item: item[1], reverse=True))
answer =  top[0][0] * top[1][0] * top[2][0]

print(answer) #138371296



####################
## PART II:
####################

least = len(top)
answer =  top[least-1][0] * top[least-2][0] * top[least-3][0]

print(answer)
