s = input()
ee = ''
ah = 1
mh = 1
for i in s:
    if i == ee:
        ah += 1
    else:
        if ah > mh: 
            mh = ah
        ah = 1
    ee = i
if ah > mh:
    mh = ah
print(mh)