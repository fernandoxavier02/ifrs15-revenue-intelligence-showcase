"""
Engine - IFRS 15 Revenue Intelligence Prototype
Core logic implementing the 5-step revenue recognition model.
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List
from models import Contract, PerformanceObligation, RecognitionMethod, RevenueScheduleEntry


def calculate_ssp_total(pobs: List[PerformanceObligation]) -> Decimal:
    """
    Step 4 (partial): Calculate total Standalone Selling Prices.
    IFRS 15.76-86: Allocate transaction price based on relative SSPs.
    """
    return sum(pob.standalone_selling_price for pob in pobs)


def allocate_transaction_price(contract: Contract) -> Contract:
    """
    Step 4: Allocate transaction price to each POB based on relative SSP.
    Formula: Allocated = Transaction Price * (SSP_POB / SSP_Total)
    """
    ssp_total = calculate_ssp_total(contract.performance_obligations)
    if ssp_total == 0:
        return contract

    for pob in contract.performance_obligations:
        ratio = pob.standalone_selling_price / ssp_total
        pob.allocated_price = (contract.transaction_price * ratio).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

    return contract


def generate_schedule(pob: PerformanceObligation) -> List[RevenueScheduleEntry]:
    """
    Step 5: Recognize revenue over time or at point in time.
    - OVER_TIME: Straight-line over months_to_recognize
    - POINT_IN_TIME: 100% recognized in month 1
    """
    schedule = []
    allocated = pob.allocated_price or Decimal("0")
    cumulative = Decimal("0")

    if pob.recognition_method == RecognitionMethod.POINT_IN_TIME:
        entry = RevenueScheduleEntry(
            month=1,
            recognized=allocated,
            deferred=Decimal("0"),
            cumulative_recognized=allocated,
        )
        schedule.append(entry)
        return schedule

    # OVER_TIME: straight-line allocation
    months = pob.months_to_recognize
    base_monthly = (allocated / months).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    remainder = allocated - (base_monthly * months)

    for m in range(1, months + 1):
        recognized = base_monthly
        if m == months:
            # Add rounding remainder to last month to ensure sum = allocated
            recognized = recognized + remainder

        cumulative = cumulative + recognized
        deferred = allocated - cumulative
        schedule.append(
            RevenueScheduleEntry(
                month=m,
                recognized=recognized.quantize(Decimal("0.01")),
                deferred=deferred.quantize(Decimal("0.01")),
                cumulative_recognized=cumulative.quantize(Decimal("0.01")),
            )
        )

    return schedule


def build_waterfall(contract: Contract) -> Contract:
    """
    Combine all POB schedules into a single contract waterfall.
    """
    if not contract.performance_obligations:
        return contract

    contract = allocate_transaction_price(contract)

    # Determine max months across all POBs
    max_months = max(
        pob.months_to_recognize if pob.recognition_method == RecognitionMethod.OVER_TIME else 1
        for pob in contract.performance_obligations
    )

    waterfall = []
    cumulative_total = Decimal("0")

    for m in range(1, max_months + 1):
        month_recognized = Decimal("0")
        month_deferred = Decimal("0")

        for pob in contract.performance_obligations:
            schedule = generate_schedule(pob)
            if m <= len(schedule):
                month_recognized = month_recognized + schedule[m - 1].recognized
                month_deferred = month_deferred + schedule[m - 1].deferred
            else:
                # POB already fully recognized
                month_deferred = month_deferred + Decimal("0")

        cumulative_total = cumulative_total + month_recognized
        waterfall.append(
            RevenueScheduleEntry(
                month=m,
                recognized=month_recognized.quantize(Decimal("0.01")),
                deferred=month_deferred.quantize(Decimal("0.01")),
                cumulative_recognized=cumulative_total.quantize(Decimal("0.01")),
            )
        )

    contract.waterfall = waterfall
    contract.status = "ACTIVE"
    return contract


def validate_contract(contract: Contract) -> bool:
    """
    Step 1 (partial): Basic contract validation (IFRS 15.9 criteria simplified).
    """
    if contract.transaction_price <= 0:
        return False
    if not contract.performance_obligations:
        return False
    if contract.start_date >= contract.end_date:
        return False
    return True
