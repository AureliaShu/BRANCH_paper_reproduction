import json

def query_generation(attributes, graph):
    queries = []
    for child, parents in graph.items():
        # e.g child: gender, child_value: female
        child_value = attributes.get(child)
        # if there is no dependency for this attribute
        if len(parents) == 0:
            if isinstance(child_value, bool) and child_value == True:
                query = f"{child} = True"
            else:
                query = f"{child} = {child_value}."
        else:
            condition_list = []
            for parent in parents:
                parent_value = attributes.get(parent)
                if isinstance(parent_value, bool) and parent_value == True:
                    condition_list.append(f"{parent} = True")
                else:
                    condition_list.append(f"{parent} = {parent_value}")
            conditions = " and ".join(condition_list)
            if isinstance(child_value, bool) and child_value == True:
                query = f"{child} = True given {conditions}"
            else:
                query = f"{child} = {child_value} given {conditions}"
        queries.append(query)
    return queries