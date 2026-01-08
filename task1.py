def group_users_by_department(api_json):# the function takes the json data 
    users = api_json.get("users", []) # from the json data, the get method is used to take the users name and append it to the list
    departments = api_json.get("departments", []) # gets department as well

    # Build lookup: departmentId -> departmentName
    department_map = {dept["id"]: dept["name"] for dept in departments} #this line creates a dict mapping just the id's to the dept names. i.e {10:Engineering, 20:Sales}

    
    grouped = {} # empty dict to store the dept_name and users are grouped according to their dept_names using the deptID

    for user in users:
        dept_name = department_map.get(user.get("departmentId"), "unknown")
        """
        the for loop here iterates over the lisyt of users, 

        the dept_name is validated using the departmentId of the users and checks if theres any match with the id's in the department_map,.
        
        so here, the only department id's that would be available are the ones that are also available among the users. any other departmentID that is not know is grouped with "unknown
        """

        if dept_name not in grouped: # This if statement checks if the dept_name already exist in the dict "grouped", else add the dept_name
            grouped[dept_name] = []

        grouped[dept_name].append(user) # here the users are appended to the dict "grouped" based on the dept_name

    return grouped # finally, the function returns the dict with all the users grouped according to their dept in a list nested in a dict





api_json={
  "users": [
    {"id": 1, "name": "Alice", "departmentId": 10},
    {"id": 2, "name": "Bob", "departmentId": 20},
    {"id": 3, "name": "Charlie", "departmentId": 10},
    {"id": 4, "name": "Goodluck", "departmentId":30} # i added this one to test for if any other dept id can be grouped
  ],
  "departments": [
    {"id": 10, "name": "Engineering"},
    {"id": 20, "name": "Sales"}
  ]
}



result = group_users_by_department(api_json)
print(result)
