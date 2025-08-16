# Defini os tipos de dados que o modelo precisará


from pydantic import BaseModel
from typing import List
import operator
from typing_extensions import Annotated



# Output da Pesquisa dos Agentes
class QueryResult(BaseModel):
    title: str = None
    url: str = None
    resume: str = None

#Carrega a informação a medida que ele vai evoluindo no modelo
class ReportState(BaseModel):
    user_input: str = None
    final_response: str = None
    queries: List[str] = []
    queries_results: Annotated[List[QueryResult], operator.add]
