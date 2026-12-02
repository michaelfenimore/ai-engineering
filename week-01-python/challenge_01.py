from decimal import Decimal

documents_per_day: int = 500
avg_input_tokens: int = 2000
avg_output_tokens: int = 400

input_per_million: Decimal = Decimal("3.00")
output_per_million: Decimal = Decimal("15.00")

operating_days_per_month: int = 22
operating_months_per_year: int = 12

monthly_budget: Decimal = Decimal("150.00")


def calculate_costs(tokens: int, price_per_million: Decimal) -> Decimal:
    """Cost in dollars for `tokens` at `price_per_million` dollars per 1M tokens."""
    return (Decimal(tokens) / 1_000_000) * price_per_million


# Step 1: total tokens per day = documents x tokens per document
daily_input_tokens = documents_per_day * avg_input_tokens
daily_output_tokens = documents_per_day * avg_output_tokens

# Step 2: convert tokens to dollars using each side's price per million
daily_input_cost = calculate_costs(daily_input_tokens, input_per_million)
daily_output_cost = calculate_costs(daily_output_tokens, output_per_million)

monthly_costs = (daily_input_cost + daily_output_cost) * operating_days_per_month
annual_costs = monthly_costs * operating_months_per_year

print("Healthcare AI Budget Estimator")
print("-------------------------------")
print(f"Documents per day: {documents_per_day:,}")
print(f"Daily input tokens: {daily_input_tokens:,}")
print(f"Daily output tokens: {daily_output_tokens:,}")
print(f"Daily total cost: ${daily_input_cost + daily_output_cost:.2f}")
print(f"Monthly costs: ${monthly_costs:.2f}")
print(f"Annual costs: ${annual_costs:,.2f}")

if monthly_costs.quantize(Decimal("0.01")) > monthly_budget:
    print(
        f"Warning: Monthly budget of ${monthly_budget:.2f} is less than estimated monthly costs of ${monthly_costs:.2f}."
    )
else:
    print(
        f"Monthly budget of ${monthly_budget:.2f} is sufficient for estimated monthly costs of ${monthly_costs:.2f}."
    )
