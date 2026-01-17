# membuat segitiga sederhana 
# metode pertama menggunakan for i in range(variabel) atau (angka)

#   *
#   **
#   ***
#   ****
#   *****
# for i in range(angka)
print("for i in range angka")
perlop = 1 
for i in range(5):
    print("*"*perlop)
    perlop +=1 
    
print(" ")


#   *
#   **
#   ***
#   ****
#   *****
# for i in range(variabel)
print("for i in range variabel")
perlop = 1 
baris = 5 
for i in range(baris):
    print("*"*perlop)
    perlop +=1 
    
print(" ")

#   *
#   **
#   ***
#   ****
#   *****
# menggunakan while loop
print("while loop")
perlop =  1 
baris = 5 
while baris >= perlop:
    print("*"*perlop)
    perlop += 1 
    

print(" ")

#     *
#    **
#   ***
#  ****
#******
# membuat spasi didalam loop nya 
print("while loop spasi")
perlop = 1 
baris = 5 
spasi = int(10/2)
while True:
    print(" "*spasi,"*"*perlop)
    perlop +=1 
    spasi -=1 
    
    # loop berhenti 
    if baris < perlop:
        break 

print(" ")


#     *
#    ***
#   *****
#  *******
# membuat segitiga
print('while loop segitiga')
perlop = 1 
baris = 10
spasi = int(10/2)
while True:
    if (perlop %2):
        print(" "*spasi,"*"*perlop)
        perlop +=1 
        spasi -=1
       
    else:
        #print(" "*spasi,"*"*perlop)
        perlop +=1 
        continue
    
    if baris < perlop:
        break
