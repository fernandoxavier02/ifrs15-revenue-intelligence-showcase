"""
Tests - IFRS 15 Revenue Intelligence Prototype
Golden tests with known-good values validated against manual spreadsheet calculations.
"""

from decimal import Decimal
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from models import Contract, PerformanceObligation, RecognitionMethod
from engine import allocate_transaction_price, generate_schedule, build_waterfall, validate_contract


def test_ssp_allocation_contract_1():
    """
    Contract 1: R$ 120.000 total
    - Licença SSP: R$ 100.000
    - Implementação SSP: R$ 25.000
    - SSP Total: R$ 125.000

    Expected allocation:
    - Licença: 120.000 * (100.000 / 125.000) = R$ 96.000,00
    - Implementação: 120.000 * (25.000 / 125.000) = R$ 24.000,00
    """
    contract = Contract(
        id=1,
        contract_number="CTR-TEST-001",
        customer_name="Test Customer",
        transaction_price=Decimal("120000.00"),
        start_date="2026-01-01",
        end_date="2026-12-31",
        performance_obligations=[
            PerformanceObligation(
                id=1,
                description="Licença",
                standalone_selling_price=Decimal("100000.00"),
                recognition_method=RecognitionMethod.OVER_TIME,
                months_to_recognize=12,
            ),
            PerformanceObligation(
                id=2,
                description="Implementação",
                standalone_selling_price=Decimal("25000.00"),
                recognition_method=RecognitionMethod.POINT_IN_TIME,
                months_to_recognize=1,
            ),
        ],
    )

    result = allocate_transaction_price(contract)
    licenca = result.performance_obligations[0]
    impl = result.performance_obligations[1]

    assert licenca.allocated_price == Decimal("96000.00")
    assert impl.allocated_price == Decimal("24000.00")
    assert licenca.allocated_price + impl.allocated_price == Decimal("120000.00")


def test_over_time_schedule_contract_2():
    """
    Contract 2: R$ 36.000, single POB, 18 months
    - Monthly recognized: 36.000 / 18 = R$ 2.000,00
    - Last month should absorb rounding
    """
    contract = Contract(
        id=2,
        contract_number="CTR-TEST-002",
        customer_name="Test Customer 2",
        transaction_price=Decimal("36000.00"),
        start_date="2026-01-01",
        end_date="2027-06-30",
        performance_obligations=[
            PerformanceObligation(
                id=3,
                description="Matrícula",
                standalone_selling_price=Decimal("40000.00"),
                recognition_method=RecognitionMethod.OVER_TIME,
                months_to_recognize=18,
            ),
        ],
    )

    result = build_waterfall(contract)
    assert len(result.waterfall) == 18

    # Month 1-17: R$ 2.000,00 each
    for i in range(17):
        assert result.waterfall[i].recognized == Decimal("2000.00")

    # Total recognized must equal transaction price
    total = sum(entry.recognized for entry in result.waterfall)
    assert total == Decimal("36000.00")


def test_point_in_time_recognition():
    """
    POB recognized at point in time must be 100% in month 1.
    """
    pob = PerformanceObligation(
        id=99,
        description="Setup",
        standalone_selling_price=Decimal("24000.00"),
        allocated_price=Decimal("24000.00"),
        recognition_method=RecognitionMethod.POINT_IN_TIME,
        months_to_recognize=1,
    )

    schedule = generate_schedule(pob)
    assert len(schedule) == 1
    assert schedule[0].recognized == Decimal("24000.00")
    assert schedule[0].deferred == Decimal("0.00")


def test_validation_rejects_invalid_contract():
    """
    Contract with zero transaction price or no POBs must fail validation.
    """
    invalid_contract = Contract(
        id=99,
        contract_number="CTR-INVALID",
        customer_name="Invalid",
        transaction_price=Decimal("0"),
        start_date="2026-01-01",
        end_date="2026-12-31",
        performance_obligations=[],
    )
    assert validate_contract(invalid_contract) is False


if __name__ == "__main__":
    test_ssp_allocation_contract_1()
    print("[PASS] test_ssp_allocation_contract_1 passed")

    test_over_time_schedule_contract_2()
    print("[PASS] test_over_time_schedule_contract_2 passed")

    test_point_in_time_recognition()
    print("[PASS] test_point_in_time_recognition passed")

    test_validation_rejects_invalid_contract()
    print("[PASS] test_validation_rejects_invalid_contract passed")

    print("\n[SUCCESS] All golden tests passed!")
