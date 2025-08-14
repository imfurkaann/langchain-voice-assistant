from __future__ import annotations
from typing import Dict, Any
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from logger import CSVLogger

class LLM:
    def __init__(self, config, csv_logger: Optional[CSVLogger] = None):
        self.llm = ChatOpenAI(
            model=config.chat_model,
            temperature=0.7,
            api_key=config.openai_api_key
        )
        self.memory = ConversationBufferMemory(return_messages=True)
        self.chain = ConversationChain(llm=self.llm, memory=self.memory, verbose=False)
        self.system_prompt = config.system_prompt
        self.logger = csv_logger

    def ask(self, user_text: str) -> str:
        if not self.memory.chat_memory.messages:
            self.memory.chat_memory.add_ai_message(self.system_prompt)
        
        response = self.chain.predict(input=user_text)
        
        if self.logger:
            self.logger.append(user_text, response)
            
        return response.strip()