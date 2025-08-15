from agent import graph

address = """
    Door no. 4/9
    Street: Temple Garden 2nd Street
    Floor: I floor
    North Block
    Area:Medavakkam Area, Chennai-600075
"""

address = """
2nd Block
Street: not found, 
Location: TCE Men's hostel
Area: Thiruparankundram  
Pin: 601015
Madurai"""

final_state = graph.invoke(
    {
        "address": address,
        "max_iterations": 3,
        "desired_score": 4.0
    }
)

print(f'Final Address: \n{final_state["final_generation"]}')
print(f'Score: {final_state["generation_score"]}')
