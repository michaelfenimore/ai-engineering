raw_name: str = "  jOhN sMiTh  "
raw_specialty: str = "  FAMILY MEDICINE "
raw_email: str = "  JOHN.SMITH@EXAMPLE.COM "
raw_patient_id: str = "001025"

print(raw_name.strip().title())
print(raw_specialty.strip().lower().replace(" ", "_"))
print(raw_email.strip().lower())
print(raw_patient_id)

raw_tokens: str = "4500"
raw_confidence: str = "0.9478"
raw_consent: str = "  TRUE  "

print(f"Tokens: {int(raw_tokens):,}")
print(f"Confidence: {float(raw_confidence):.2%}")
print(f"Consent: {raw_consent.strip().capitalize()}")

## Number of FUll batches
total_documents: int = 1250
batch_size: int = 100

full_batches: int = total_documents // batch_size
remaining_documents: int = total_documents % batch_size

print(f"Full batches: {full_batches}")
print(f"Remaining documents: {remaining_documents}")
print(f"Total Batches: {full_batches + (1 if remaining_documents > 0 else 0)}")

print(" ")

specialty: str = "neurology"
audience: str = "medical students"
max_words: int = 250
include_references: bool = True

prompt01: str = (
    f"You are a medical education assistant\n\n"
    f"Specialty: {specialty.title()}\n"
    f"Audience: {audience.capitalize()}\n"
    f"Maximum response length: {max_words} words\n"
    f"Include references: {'Yes' if include_references else 'No'}"
)
prompt02: str = f"""
You are a medical education assistant

Specialty: {specialty.title()}
Audience: {audience.capitalize()}
Maximum response length: {max_words} words
Include references: {"Yes" if include_references else "No"}
""".strip()

print(prompt02)
