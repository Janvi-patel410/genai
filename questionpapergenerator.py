from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputPraser

import os

load_dotenv()

app = FastAPI()


llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPEN_API_KEY")
)



class QuestionPaperBody(BaseModel):
    topic: str
    totalMarks: int
    questionType: str
    marksPerQuestion: int

class Question(BaseModel):
    Ques : str
    Options : list[str]
    answer : str

class QuestionPaper(BaseModel):
    passing_marks : int
    questions : list[Question]

parser = PydanticOutputPraser(pydantic_object=QuestionPaper)



@app.post("/questionpaperGenerator")
async def generate_question_paper(data: QuestionPaperBody):


    prompt = ChatPromptTemplate.from_messages([
     
    ])

    

    chain = prompt | llm | parser

    response = chain.invoke({
        "topic" : data.topic,
        "totalMarks" : data.totalMarks,
        "questionType" : data.questionType,
        "format" : parser.get_format_instructions()
    })

    # STRING FORMAT IN TERMINAL
    print("\n========== QUESTION PAPER ==========\n")
    print(response)

    # JSON FORMAT
    return {
        "topic": data.topic,
        "questionType": data.questionType,
        "questionPaper": response
    }
# from fastapi import FastAPI
# from pydantic import BaseModel
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser

# import os

# # Load environment variables
# load_dotenv()

# # FastAPI app
# app = FastAPI()

# # OpenAI LLM
# llm = ChatOpenAI(
#     model="gpt-3.5-turbo",
#     api_key=os.getenv("OPENAI_API_KEY")
# )

# # Request body model
# class QuestionPaperBody(BaseModel):
#     topic: str
#     totalMarks: int
#     questionType: str
#     marksPerQuestion: int

# # Question model
# class Question(BaseModel):
#     Ques: str
#     Options: list[str]
#     answer: str

# # Final output model
# class QuestionPaper(BaseModel):
#     passing_marks: int
#     questions: list[Question]

# # Parser
# parser = PydanticOutputParser(pydantic_object=QuestionPaper)

# # API endpoint
# @app.post("/questionpaperGenerator")
# async def generate_question_paper(data: QuestionPaperBody):

#     prompt = ChatPromptTemplate.from_messages([
#         (
#             "system",
#             "You are a question paper generator. "
#             "Generate output strictly in JSON format.\n"
#             "{format_instructions}"
#         ),
#         (
#             "user",
#             "Generate {questionType} questions on {topic}. "
#             "Each question carries {marksPerQuestion} marks. "
#             "Total marks should be {totalMarks}."
#         )
#     ])

#     chain = prompt | llm | parser

#     response = chain.invoke({
#         "topic": data.topic,
#         "totalMarks": data.totalMarks,
#         "questionType": data.questionType,
#         "marksPerQuestion": data.marksPerQuestion,
#         "format_instructions": parser.get_format_instructions()
#     })

#     print("\n========== QUESTION PAPER ==========\n")
#     print(response)

#     return {
#         "topic": data.topic,
#         "questionType": data.questionType,
#         "questionPaper": response.model_dump()
#     }