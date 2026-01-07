tressure= {
          "box1":"gold",
          "box2":"silver",
          "box3":"diamond" ,
          "box4":"platinum"
}
print(tressure["box3"])

#add key value of box 5 iron

tressure["box5"]="iron"
print(tressure)

#chk box6 exist if not add box6 copper

if "box6" not in tressure:
    tressure["box6"]="copper"
print(tressure)    

#itreating dictionary

for k in tressure:
    print(k,tressure[k])

#all keys print

for k in tressure:
    print(k)   

    