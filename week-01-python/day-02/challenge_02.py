raw_document_id: str = "  doc-001025  "
raw_title: str = "  advances in cardiovascular medicine  "
raw_specialty: str = "  CARDIOLOGY  "
raw_author_email: str = "  Researcher@Example.COM "
raw_word_count: str = "3500"
raw_confidence_score: str = "0.78"
raw_approved: str = " TRUE "

min_word_count: int = 100
max_word_count: int = 5000
min_confidence_score: float = 0.85
estimated_tokens_per_word: float = 1.3

max_document_tokens: int = 4000

checks: dict[str, bool] = {
    "Document ID": raw_document_id.strip().upper() == "DOC-001025",
    "Document Title": raw_title.strip().lower()
    == "advances in cardiovascular medicine",
    "Specialty": raw_specialty.strip().lower() == "cardiology",
    "Author Email": raw_author_email.strip().lower() == "researcher@example.com",
    "Word Count": min_word_count <= int(raw_word_count) <= max_word_count,
    "Confidence Score": float(raw_confidence_score) >= min_confidence_score,
    "Approval": raw_approved.strip().capitalize() == "True",
    "Token Limit": int(float(raw_word_count) * estimated_tokens_per_word)
    <= max_document_tokens,
}

validation_rows = "\n".join(
    f"{name + ':':<20} {'PASS' if passed else 'FAIL'}"
    for name, passed in checks.items()
)
process_status = "PASS" if all(checks.values()) else "FAIL"

failure_messages: dict[str, str] = {
    "Document ID": "Document ID does not match the expected ID.",
    "Document Title": "Document title does not match the expected title.",
    "Specialty": "Specialty is not cardiology.",
    "Author Email": "Author email does not match the expected address.",
    "Word Count": "Word count is outside the allowed range.",
    "Confidence Score": "Confidence score is below the required threshold.",
    "Approval": "Document has not been approved.",
    "Token Limit": "Estimated tokens exceed the processing limit.",
}

rejection_reasons = [
    failure_messages[name] for name, passed in checks.items() if not passed
]

rejection_block = (
    "\nRejection reasons:\n" + "\n".join(f"- {reason}" for reason in rejection_reasons)
    if rejection_reasons
    else ""
)

output = f"""
============================================
 HEALTHCARE AI DOCUMENT VALIDATOR
============================================

{"Document ID:":<20} {raw_document_id.strip().upper()}
{"Title:":<20} {raw_title.strip().title()}
{"Specialty:":<20} {raw_specialty.strip().lower()}
{"Author Email:":<20} {raw_author_email.strip().lower()}

{"Word Count:":<20} {int(raw_word_count):,}
{"Estimated Tokens:":<20} {int(float(raw_word_count) * estimated_tokens_per_word):,}
{"Token Limit:":<20} {max_document_tokens:,}
{"Confidence Score:":<20} {float(raw_confidence_score):.2%}
{"Approved:":<20} {"Yes" if raw_approved.strip().capitalize() == "True" else "No"}

--------------------------------------------
VALIDATION RESULTS
--------------------------------------------

{validation_rows}

Process Status: {process_status}
{rejection_block}
"""
print(output)
