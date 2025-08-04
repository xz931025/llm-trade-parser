from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, RootModel, ValidationError
from langchain.prompts import PromptTemplate
from langchain_community.llms import Ollama
from typing import List, Optional
import os

class TradeRecord(BaseModel):
    symbol: str
    timestamp: str
    quantity: float
    price: float
    direction: str
    orderType: Optional[str] = None

class TradeRecords(RootModel[List[TradeRecord]]):
    pass

parser = PydanticOutputParser(pydantic_object=TradeRecords)

with open(os.path.join(os.path.dirname(__file__), "prompt_template.txt"), "r", encoding="utf-8") as f:
    prompt_template = f.read()

prompt = PromptTemplate(
    template=prompt_template,
    input_variables=["content"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

llm = Ollama(model="phi3")  # 替换为你的模型名
chain = prompt | llm | parser

def parse_trade_text(text):
    try:
        # 1. 渲染 prompt
        prompt_str = prompt.format(content=text)
        # 2. 调用 LLM
        llm_output = llm.invoke(prompt_str)
        print("LLM 原始输出：", llm_output)  # 这里可以看到 LLM 的原始输出
        # 3. 解析
        records = parser.invoke(llm_output)
        return [r.dict() for r in records.root]
    except (ValidationError, Exception) as e:
        raise ValueError(f"解析或校验失败: {e}")
