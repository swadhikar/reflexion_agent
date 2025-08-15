from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm import chat_model


def call_llm(prompt_template, **context):
    prompt = ChatPromptTemplate.from_template(prompt_template)
    chain = prompt | chat_model | StrOutputParser()
    return chain.invoke(context)


def call_llm_structured(prompt_template, structure, **context):
    prompt = ChatPromptTemplate.from_template(prompt_template)
    chain = prompt | chat_model.with_structured_output(structure)
    return chain.invoke(context)


def evaluate(generation, original_prompt, evaluation_prompt, structure):
    response = call_llm_structured(
        evaluation_prompt,
        structure,
        prompt=original_prompt,
        output=generation
    )

    average_score = (response.accuracy_score + response.relevance_score +
                     response.clarity_score + response.conciseness_score) / 4
    return average_score, response.reasoning


if __name__ == '__main__':
    ...
