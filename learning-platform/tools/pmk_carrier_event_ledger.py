"""Paper II's uniform D4 reflection ledger, Eqs. (4) and (5).

Enumerating every basis label exactly once gives the uniform average.
Label changes and minus-port flags are two different events on that
ensemble, with separate costs under the supplied primitive toll.
"""

from math import fsum
from typing import NamedTuple

from pmk_actual_root_repair import GLUE_CLASS_CARRIERS, Carrier, actual_root_repair
from pmk_interference_readout import interference_readout, price_comparison_weight


class CarrierEvent(NamedTuple):
    input_label: Carrier
    output_label: Carrier
    flag_probability: float

    @property
    def changed_label(self) -> bool:
        return self.input_label != self.output_label


class CarrierEventCosts(NamedTuple):
    changed_label_cost: float
    interference_repair_cost: float


class CarrierClassLedger(NamedTuple):
    events: tuple[CarrierEvent, ...]

    @property
    def changed_label_rate(self) -> float:
        return sum(event.changed_label for event in self.events) / len(self.events)

    @property
    def interference_flag_rate(self) -> float:
        return fsum(event.flag_probability for event in self.events) / len(self.events)

    def expected_costs(self, *, primitive_cost: float, events_per_repair: int = 1) -> CarrierEventCosts:
        """Price one event per changed label and the supplied work per flag."""
        _, changed_cost = price_comparison_weight(self.changed_label_rate, primitive_cost=primitive_cost)
        _, repair_cost = price_comparison_weight(
            self.interference_flag_rate, primitive_cost=primitive_cost, events_per_repair=events_per_repair,
        )
        return CarrierEventCosts(changed_cost, repair_cost)


def carrier_event_ledger() -> dict[int, CarrierClassLedger]:
    """Enumerate both reflection events for all eight labels of every class."""
    ledgers = {}
    for glue_class, labels in GLUE_CLASS_CARRIERS.items():
        events = []
        for label in sorted(labels):
            reference = {label: 1 + 0j}
            reflected = actual_root_repair(reference, glue_class=glue_class)
            (output_label,) = reflected
            flag = interference_readout(reference, reflected).repair_probability
            events.append(CarrierEvent(label, output_label, flag))
        ledgers[glue_class] = CarrierClassLedger(tuple(events))
    return ledgers
