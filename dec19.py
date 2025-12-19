# level 2 task
# create 2025 movies dict 
# movie name is dict and list of all cast is value of dict

movies2025 = {}
movies2025 = dict()
d_cast = ["RANVEER SINGH","SANJAY DUTT","R.MADHAVAN","SARA ARJUN","SAUMYA TANDON"]
c_cast = ["VICKY KAUSHAL","RASHMIKA MANDANNA","AKSHAYE KHANNA","ANKIT SHARMA","ASHISH PATODE"]
s_cast = ["AHAAN PANDAY","ANNET PADDA","SID MAKKAR","RITIKA MURTHY","ALAM KHAN"]
p_cast = ["HRITHIK ROSHAN","KIARA ADVANI","ANIL KAPOOR","BOBBY DEOL","GAUTAM GULATHI"]

movies2025["DHURANDHAR"]=d_cast
movies2025["CHHAVA"]=c_cast
movies2025["SAIYAARA"]=s_cast
movies2025["WAR2"]=p_cast

print("movies2025 dictionary:", movies2025)

# names in movies2025...
for names in movies2025.keys():
    print("Movies Name:",names)


for names ,casts in movies2025.items():
    print(names,"total cast:",len(casts))

# display movie names whose names akshay khanna
count = 0 
for  names, cast in movies2025.items():
    if "AKSHAYE KHANNA" in cast:
        print("movies with AKSHAYE KHANNA:",names)
        count +=1
print("total movies with AKSHAYE KHANNA :",count)

# HOMEWORK

print(movies2025["DHURANDHAR"][2])          # R.MADHAVAN

print(movies2025["DHURANDHAR"][2][-1])        # N

print(movies2025["WAR2"][4][4])               # A

# add new movie
d_caste = ["AKSHAY KUMAR","ARSHAD WARSI","SAURABH SHUKLA"]
movies2025["JOLLY LLB 3"]=d_caste
print(movies2025)


