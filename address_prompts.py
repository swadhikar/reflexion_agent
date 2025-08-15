address_prompt_template = """
Look at the context given below to extract the address format in JSON format.

<context>
{context}
</context> 

Required info:
            line_1 should not be empty 
            line_1 should contain only the door no. and floor if any. 
            line_1 should not contain street name
            line_2 should contain only apartment/ flat names 
            line_2 should not contain street name
            street should contain only street name and area name, if present
            if street name be empty string if its not found
            street name should not contain city name

Required format:
{{
    "address": {{
        "line_1": "<address line 1>", 
        "line_2": "<address line 2>", 
        "street": "<street name>",
        "city": "<city>",
        "pincode": "<pincode>"
    }}
}}

Important Notes:
    For example,
        Address = 4/9, Temple Garden 2nd Street, I floor, North Block, Medavakkam, Chennai-600075
        {{
            'address': {{
                'line_1': '4/9,  I floor',
                'line_2': 'North Block',
                'street': 'Temple Garden 2nd Street, Medavakkam',
                'city': 'Chennai',
                'pincode': '600075'
            }}
        }}
"""

evaluation_prompt = """
    You are an expert AI evaluator. Your task is to score a Large Language Model's output based on a prompt.
    You must provide a score for each criterion and a detailed reasoning for all scores.

    The scores should be based on the following criteria:
    - Accuracy: Is the output factually correct and free of hallucinations?
        Points to ponder:
            line_1 should not be empty 
            line_1 should contain only the door no. and floor if any. 
            line_1 should not contain street name
            line_2 should contain only apartment/ flat names 
            line_2 should not contain street name
            street should contain only street name and area name, if present
            if street name be empty string if its not found
            street name should not contain city name
            
    - Relevance: Does the output directly and completely address the user's prompt?
    - Clarity: Is the output easy to understand and well-structured?
    - Conciseness: Is the output free of unnecessary fluff or repetition?
    
    Now, perform a step-by-step analysis to determine the scores for each criterion based on the rules.
    Then, provide the final scores and reasoning.

    Here is the original prompt:
    <prompt>
    {prompt}
    </prompt>

    Here is the LLM's output:
    <output>
    {output}
    </output>

    Evaluate the output and provide a score from 1 to 5 for each criterion, along with detailed reasoning.
    Your response must be a JSON object that adheres to the Pydantic model structure provided.
"""