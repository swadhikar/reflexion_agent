from langgraph.graph import StateGraph
from langgraph.graph import END
from address_prompts import address_prompt_template, evaluation_prompt
from functions import call_llm, evaluate

from models import ReflexionAddressState, EvaluationResult


def generate(state: ReflexionAddressState) -> ReflexionAddressState:
    address = state['address']
    prompt = state.get('prompt', address_prompt_template)

    feedback = state.get('feedback', '')
    if feedback:
        prompt += f"""Important feedback from previous attempt:\n{feedback}
        original address:\n{address}
        apply these corrections."""

    state["prompt"] = prompt
    generation = call_llm(prompt, context=address)
    state['generation'] = generation
    return state


def reflect(state: ReflexionAddressState) -> ReflexionAddressState:
    current_generation_score = state.get('generation_score', 0)

    # score generation
    generation_score, feedback = evaluate(
        state['generation'],
        state['prompt'],
        evaluation_prompt,
        EvaluationResult
    )

    # Inject reasoning
    print(f'Got feedback: {feedback}')
    state['feedback'] =  feedback

    # capture iteration
    state['iterations'] = state.get('iterations', 0) + 1

    # if score > previous score update the generation_score
    if generation_score > current_generation_score:
        state['generation_score'] = generation_score
        state['final_generation'] = state['generation']

    print(f'Iteration {state['iterations']}:\nAddress:\n{state["final_generation"]}')
    print(f'Score: {state["generation_score"]}')
    return state


def should_continue(state: ReflexionAddressState) -> str:
    if state['generation_score'] >= state["desired_score"]:
        print(f'Optimum result achieved. Exiting...')
        return "end"
    elif state.get('iterations', 0) >= state['max_iterations']:
        print(f'Maximum iterations achieved. Exiting...')
        return "end"

    return "retry"


state_graph = StateGraph(ReflexionAddressState)

# Nodes
state_graph.add_node('generate', generate)
state_graph.add_node('reflect', reflect)

# Edges
state_graph.add_edge("generate", "reflect")
state_graph.add_conditional_edges(
    "reflect",
    should_continue,
    path_map={
        "retry": "generate",
        "end": END
    }
)

# Entry point
state_graph.set_entry_point("generate")

graph = state_graph.compile()
