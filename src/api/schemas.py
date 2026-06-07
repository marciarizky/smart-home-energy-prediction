from pydantic import BaseModel

class EnergyInput(BaseModel):

    T1: float
    RH_1: float
    T2: float
    RH_2: float