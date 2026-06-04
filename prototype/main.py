"""
Main - IFRS 15 Revenue Intelligence Prototype
FastAPI application exposing the 5-step revenue recognition engine.
"""

from decimal import Decimal
from typing import List
from fastapi import FastAPI, HTTPException
from models import Contract, ContractSummary, RevenueScheduleEntry
from database import db

app = FastAPI(
    title="IFRS 15 Revenue Intelligence — Prototype",
    description="Educational prototype demonstrating the 5-step revenue recognition model with synthetic data.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "IFRS 15 Revenue Intelligence Prototype",
        "docs": "/docs",
        "endpoints": ["/contracts", "/contracts/{id}", "/contracts/{id}/waterfall"],
    }


@app.get("/contracts", response_model=List[ContractSummary])
def list_contracts():
    """List all contracts with summary information."""
    summaries = []
    for c in db.get_all():
        total_allocated = sum(
            (pob.allocated_price or Decimal("0")) for pob in c.performance_obligations
        )
        total_recognized = (
            c.waterfall[-1].cumulative_recognized if c.waterfall else Decimal("0")
        )
        total_deferred = c.waterfall[-1].deferred if c.waterfall else Decimal("0")
        summaries.append(
            ContractSummary(
                contract_id=c.id,
                customer_name=c.customer_name,
                total_transaction_price=c.transaction_price,
                total_allocated=total_allocated,
                total_recognized=total_recognized,
                total_deferred=total_deferred,
                pob_count=len(c.performance_obligations),
                status=c.status,
            )
        )
    return summaries


@app.get("/contracts/{contract_id}", response_model=Contract)
def get_contract(contract_id: int):
    """Get full contract details including POBs and revenue schedule."""
    contract = db.get_by_id(contract_id)
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
    return contract


@app.get("/contracts/{contract_id}/waterfall")
def get_waterfall(contract_id: int):
    """Get revenue waterfall for a specific contract."""
    contract = db.get_by_id(contract_id)
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")

    return {
        "contract_id": contract.id,
        "contract_number": contract.contract_number,
        "customer": contract.customer_name,
        "total_transaction_price": float(contract.transaction_price),
        "performance_obligations": [
            {
                "id": pob.id,
                "description": pob.description,
                "standalone_selling_price": float(pob.standalone_selling_price),
                "allocated_price": float(pob.allocated_price) if pob.allocated_price else None,
                "recognition_method": pob.recognition_method.value,
                "months_to_recognize": pob.months_to_recognize,
            }
            for pob in contract.performance_obligations
        ],
        "waterfall": [
            {
                "month": entry.month,
                "recognized": float(entry.recognized),
                "deferred": float(entry.deferred),
                "cumulative_recognized": float(entry.cumulative_recognized),
            }
            for entry in contract.waterfall
        ],
    }
