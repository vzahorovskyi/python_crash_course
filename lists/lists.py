bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message = f"My firs bycicle was a {bicycles[0].title()}."
print(message)
#names 
names = ['Eric', 'John', 'Francis']
print(names[0])
print(names[1].upper())
print(f"Dear {names[2]}, let's learn Python!")
#transportation
transport = ['motorcycle', 'car', 'truck']
print(f"I would like to own a Honda {transport[0]}.")
print(f"My dream is to ride my own Porsche 911 {transport[1]} one day.")
print(f"My new Porsche will be delivere by a Mercedes {transport[2]}.")
transport.insert(0, 'f1 sports car')
print(transport)
del transport[0]
print(transport)
pop_transp = transport.pop()
print(transport)
print(pop_transp)