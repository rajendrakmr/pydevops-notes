a=[1000,500,True,"Mera",5.6]
print(a)


clouds =list()
clouds.append("aws")
clouds.append("azure")
clouds.append("gcp")
clouds.append('allibaba')
clouds.append('utho')
# print(clouds)
# print("Length of list is: ",len(clouds))

# print("world leader of cloud service provider is: ",clouds[0])
# print("Indian cloud cloud service provider is: ",clouds[4])

# print(dir(clouds))
for i in clouds:
    if i =="aws":
        print("Market leader cloud provder",i)
    elif i=="utho":
         print("Indian cloud provder",i)
    else:
        
        print("Cloud provider",i)
