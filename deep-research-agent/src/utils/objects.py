from pydantic import BaseModel,Field
from typing import List

class Analayst(BaseModel):
    affiliations:str = Field(description="Primary affialiation of the analyst")
    name:str = Field(description="Name of the anaylst")
    role:str = Field(description="Role of the analyst in the context of the topic")
    description:str = Field(description="Description of teh analyst focus,concerns and other stuff")

    @property
    def persona(self):
        return f"Name: {self.name} \n Role:{self.role} \n Affiliations: {self.affiliations}"
        