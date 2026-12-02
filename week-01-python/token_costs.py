from decimal import Decimal

model_name = "Example AI Model"

input_tokens = 2500
output_tokens = 750

input_price_per_million = Decimal("3.00")
output_price_per_million = Decimal("15.00")

input_cost = Decimal(input_tokens) / 1_000_000 * input_price_per_million
output_cost = Decimal(output_tokens) / 1_000_000 * output_price_per_million

total_cost = input_cost + output_cost

print(f"Model: {model_name}")
print(f"Input tokens: {input_tokens:,}")
print(f"Output tokens: {output_tokens:,}")
print(f"Input cost: ${input_cost:.4f}")
print(f"Output cost: ${output_cost:.4f}")
print(f"Total cost: ${total_cost:.4f}")
