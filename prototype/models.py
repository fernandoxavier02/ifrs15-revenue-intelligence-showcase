"""
Models - IFRS 15 Revenue Intelligence Prototype
Simplified Pydantic models for the 5-step revenue recognition engine.
"""

from decimal import Decimal
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class RecognitionMethod(str, Enum):
    OVER_TIME = "OVER_TIME"
    POINT_IN_TIME = "POINT_IN_TIME"


class ContractStatus(str, Enum):
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"


class PerformanceObligation(BaseModel):
    id: int
    description: str
    standalone_selling_price: Decimal = Field(..., ge=0)
    allocated_price: Optional[Decimal] = None
    recognition_method: RecognitionMethod
    months_to_recognize: int = Field(default=1, ge=1)


class RevenueScheduleEntry(BaseModel):
    month: int
    recognized: Decimal
    deferred: Decimal
    cumulative_recognized: Decimal


class Contract(BaseModel):
    id: int
    contract_number: str
    customer_name: str
    customer_cnpj: str = "00.000.000/0001-00"
    transaction_price: Decimal = Field(..., ge=0)
    currency: str = "BRL"
    start_date: str
    end_date: str
    status: ContractStatus = ContractStatus.DRAFT
    performance_obligations: List[PerformanceObligation] = []
    waterfall: List[RevenueScheduleEntry] = []


class ContractSummary(BaseModel):
    contract_id: int
    customer_name: str
    total_transaction_price: Decimal
    total_allocated: Decimal
    total_recognized: Decimal
    total_deferred: Decimal
    pob_count: int
    status: ContractStatus
