


#1

def get_engineering_high_salary_employees(coll):
    res = coll.find({"job_role.department":"Engineering","salary":{"$gt":65000}}
              ,{"employee_id":1,"name":1,"salary":1,"_id":0})
    return list(res)


#2

def get_employees_by_age_and_role(coll):
    res = coll.find({"$and":[{"age":{"$gte":30,"$lte":45}},{"job_role.title":{"$in":["Engineer","Specialist"]}}]},
                {"_id":0})

    return list(res)




#3

def get_top_seniority_employees_excluding_hr(coll):
    res = coll.find({"job_role.department":{"$ne":"HR"}},{"_id":0}).limit(7).sort({"years_at_company":-1})
    return list(res)


#4

def get_employees_by_age_or_seniority(coll):
    res = coll.find({'$or':[{"age":{"$gt":50}},{"years_at_company":{"$lt":3}}]},
                    {"employee_id":1,"name":1,"age":1,"years_at_company":1,"_id":0})
    return list(res)




#5

def get_managers_excluding_departments(coll):
    res = coll.find({"$and":[{"job_role.title":"Manager"},
                             {"job_role.department":{"$nin":["Sales","Marketing"]}}]},
                            {"_id":0})
    return list(res)




#6
def get_employees_by_lastname_and_age(coll):
    res = coll.find({"$and":[{"$or":[{"name":{"$regex":"Nelson$"}},{"name":{"$regex":"Wright$"}}]},{"age":{"$lt":35}}]}
                    ,{"name":1,"age":1,"job_role.department":1,"_id":0})
    return list(res)



