"""
Database - IFRS 15 Revenue Intelligence Prototype
In-memory SQLite database with synthetic seed data.
"""

import json
from decimal import Decimal
from pathlib import Path
from typing import List, Optional
from models import Contract, PerformanceObligation, RecognitionMethod
from engine import build_waterfall, validate_contract


class InMemoryDB:
    def __init__(self):
        self.contracts: dict[int, Contract] = {}
        self._load_seed_data()

    def _load_seed_data(self):
        """Load 100% synthetic contracts for demonstration."""
        seed_path = Path(__file__).parent / "data" / "seed_contracts.json"
        if seed_path.exists():
            with open(seed_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    contract = self._deserialize_contract(item)
                    if validate_contract(contract):
                        contract = build_waterfall(contract)
                        self.contracts[contract.id] = contract
        else:
            self._create_default_seed()

    def _create_default_seed(self):
        """Fallback seed if JSON file is missing."""
        contract1 = Contract(
            id=1,
            contract_number="CTR-2026-00001",
            customer_name="Empresa Fictícia S.A.",
            customer_cnpj="00.000.000/0001-00",
            transaction_price=Decimal("120000.00"),
            currency="BRL",
            start_date="2026-01-01",
            end_date="2026-12-31",
            performance_obligations=[
                PerformanceObligation(
                    id=1,
                    description="Licença SaaS Anual",
                    standalone_selling_price=Decimal("100000.00"),
                    recognition_method=RecognitionMethod.OVER_TIME,
                    months_to_recognize=12,
                ),
                PerformanceObligation(
                    id=2,
                    description="Implementação e Configuração",
                    standalone_selling_price=Decimal("25000.00"),
                    recognition_method=RecognitionMethod.POINT_IN_TIME,
                    months_to_recognize=1,
                ),
            ],
        )

        contract2 = Contract(
            id=2,
            contract_number="CTR-2026-00002",
            customer_name="Educação Exemplo Ltda.",
            customer_cnpj="11.111.111/0001-11",
            transaction_price=Decimal("36000.00"),
            currency="BRL",
            start_date="2026-01-01",
            end_date="2027-06-30",
            performance_obligations=[
                PerformanceObligation(
                    id=3,
                    description="Matrícula Curso de Pós-Graduação",
                    standalone_selling_price=Decimal("40000.00"),
                    recognition_method=RecognitionMethod.OVER_TIME,
                    months_to_recognize=18,
                ),
            ],
        )

        for c in [contract1, contract2]:
            if validate_contract(c):
                c = build_waterfall(c)
                self.contracts[c.id] = c

    def _deserialize_contract(self, data: dict) -> Contract:
        """Deserialize contract from JSON dict with Decimal handling."""
        pobs = []
        for pob_data in data.get("performance_obligations", []):
            pobs.append(
                PerformanceObligation(
                    id=pob_data["id"],
                    description=pob_data["description"],
                    standalone_selling_price=Decimal(str(pob_data["standalone_selling_price"])),
                    recognition_method=RecognitionMethod(pob_data["recognition_method"]),
                    months_to_recognize=pob_data.get("months_to_recognize", 1),
                )
            )

        return Contract(
            id=data["id"],
            contract_number=data["contract_number"],
            customer_name=data["customer_name"],
            customer_cnpj=data.get("customer_cnpj", "00.000.000/0001-00"),
            transaction_price=Decimal(str(data["transaction_price"])),
            currency=data.get("currency", "BRL"),
            start_date=data["start_date"],
            end_date=data["end_date"],
            status=data.get("status", "DRAFT"),
            performance_obligations=pobs,
        )

    def get_all(self) -> List[Contract]:
        return list(self.contracts.values())

    def get_by_id(self, contract_id: int) -> Optional[Contract]:
        return self.contracts.get(contract_id)


# Singleton instance
db = InMemoryDB()
