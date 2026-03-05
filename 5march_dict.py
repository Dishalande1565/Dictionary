
# level 2 task
# create 2025 movies dict 
# movie name is dict and list of all cast is value of dict

# movies2025 = {}
# movies2025 = dict()
# d_cast = ["AKSHAYE KHANNA","RANVEER SINGH","SANJAY DUTT","R.MADHAVAN","SARA ARJUN","SAUMYA TANDON"]
# c_cast = ["VICKY KAUSHAL","RASHMIKA MANDANNA","AKSHAYE KHANNA","ANKIT SHARMA","ASHISH PATODE"]
# s_cast = ["AHAAN PANDAY","ANNET PADDA","SID MAKKAR","RITIKA MURTHY","ALAM KHAN"]
# p_cast = ["HRITHIK ROSHAN","KIARA ADVANI","ANIL KAPOOR","BOBBY DEOL","GAUTAM GULATHI"]

# movies2025["DHURANDHAR"]=d_cast
# movies2025["CHHAVA"]=c_cast
# movies2025["SAIYAARA"]=s_cast
# movies2025["WAR2"]=p_cast

# print("movies2025 dictionary:", movies2025)

# names in movies2025...
# for names in movies2025.keys():
#     print("Movies Name:",names)


# for names ,casts in movies2025.items():
#     print(names,"total cast:",len(casts))

# display movie names whose names akshay khanna
# count = 0 
# for  names, cast in movies2025.items():
#     if "AKSHAYE KHANNA" in cast:
#         print("movies with AKSHAYE KHANNA:",names)
#         count +=1
# print("total movies with AKSHAYE KHANNA :",count)



# HOMEWORK

# print(movies2025["DHURANDHAR"][0][::-1])          # Reversed AKSHAYE KHANNA

# print(movies2025["DHURANDHAR"][0].split()[-1])  # Outputs: KHANNA

# print(movies2025["DHURANDHAR"][2])          # R.MADHAVAN

# print(movies2025["DHURANDHAR"][2][-1])        # N

# print(movies2025["WAR2"][4][4])               # A



# # add new movie
# d_caste = ["AKSHAY KUMAR","ARSHAD WARSI","SAURABH SHUKLA"]
# movies2025["JOLLY LLB 3"]=d_caste
# print(movies2025)




#level 0  
# for movie, actors in movies2025.items():
#     print(movie, "-->" )

#     for actor in actors:
#         print(actor)

#     print("==*2025 Movies*==")


# #level 1
# for k, v in movies2025.items():
#     print(k, "-->", v)
#     for actor in v:
#         print("\t, actor")
#         for nm in a.split(:)
#             print("\t\t", nm)




#level 2

#TASK--> create a dict of students in div A with their name, subjects and marks.

div_A = {
    1: {"name": "jay", "sub": ["math", "science", "phy", "chem"], "marks": [90, 87, 85, 75]},
    2: {"name": "disha", "sub": ["math", "science", "phy", "chem"], "marks": [99, 67, 87, 99]},
    3: {"name": "priya", "sub": ["math", "science", "phy", "chem"], "marks": [97, 80, 80, 95]}
}

# print(div_A)

for key, student in div_A.items():
    if student["name"] == "jay":
        avg_marks = sum(student["marks"]) / len(student["marks"])
        print(f"jay (ID {key}) --> avg marks: {avg_marks:.2f}")


for key, student in div_A.items():
    if student["name"] == "disha":
        avg_marks = sum(student["marks"]) / len(student["marks"])
        print(f"disha (ID {key}) --> avg marks: {avg_marks:.2f}")


for key, student in div_A.items():
    if student["name"] == "priya":
        avg_marks = sum(student["marks"]) / len(student["marks"])
        print(f"priya (ID {key}) --> avg marks: {avg_marks:.2f}")

#OUTPUT:
# jay (ID 1) --> avg marks: 84.25
# disha (ID 2) --> avg marks: 88.00
# priya (ID 3) --> avg marks: 88.00
