from dataclasses import dataclass

@dataclass
class LedgerSummary:
    confirmed_receipts_usd: float | None = 0.0
    fees_usd: float | None = 0.0
    refunds_usd: float | None = 0.0
    production_cost_usd: float | None = 0.0
    marketing_cost_usd: float | None = 0.0
    infra_cost_usd: float | None = 0.0
    model_cost_usd: float | None = 0.0
    support_cost_usd: float | None = 0.0

    def operating_profit_usd(self) -> float | None:
        fields = (self.confirmed_receipts_usd, self.fees_usd, self.refunds_usd, self.production_cost_usd, self.marketing_cost_usd, self.infra_cost_usd, self.model_cost_usd, self.support_cost_usd)
        if any(v is None for v in fields):
            return None
        costs = self.fees_usd + self.refunds_usd + self.production_cost_usd + self.marketing_cost_usd + self.infra_cost_usd + self.model_cost_usd + self.support_cost_usd
        return round(self.confirmed_receipts_usd - costs, 4)

def sum_valid_receipts(entries: list[dict]) -> float:
    return round(sum(float(e['amount_usd']) for e in entries if e.get('confirmed') and e.get('independent_buyer') and not e.get('simulated') and not e.get('own_purchase') and not e.get('promo_credit')), 4)
