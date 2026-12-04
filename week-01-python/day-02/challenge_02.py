import math

raw_document_id: str = "  doc-001025  "
raw_title: str = "  advances in cardiovascular medicine  "
raw_specialty: str = "  CARDIOLOGY  "
raw_author_email: str = "  Researcher@Example.COM "
raw_word_count: str = "3500"
raw_confidence_score: str = "0.78"
raw_approved: str = " TRUE "

MIN_WORD_COUNT: int = 100
MAX_WORD_COUNT: int = 5000
MIN_CONFIDENCE_SCORE: float = 0.85
MAX_CONFIDENCE_SCORE: float = 1.0
ESTIMATED_TOKENS_PER_WORD: float = 1.3
MAX_DOCUMENT_TOKENS: int = 4000

# Normalize and convert incoming data
document_id: str = raw_document_id.strip().upper()
document_title: str = raw_title.strip().title()
specialty: str = raw_specialty.strip().lower()
author_email: str = raw_author_email.strip().lower()
word_count: int = int(raw_word_count)
confidence_score: float = float(raw_confidence_score)
approved: bool = raw_approved.strip().capitalize() == "True"
estimated_tokens: int = math.ceil(word_count * ESTIMATED_TOKENS_PER_WORD)

checks: dict[str, bool] = {
    "Document ID": document_id.startswith("DOC-"),
    "Document Title": bool(document_title),
    "Specialty": bool(specialty),
    "Author Email": "@" in author_email and author_email.endswith(".com"),
    "Word Count": MIN_WORD_COUNT <= word_count <= MAX_WORD_COUNT,
    "Confidence Score": MIN_CONFIDENCE_SCORE
    <= confidence_score
    <= MAX_CONFIDENCE_SCORE,
    "Approval": approved,
    "Token Limit": estimated_tokens <= MAX_DOCUMENT_TOKENS,
}

validation_rows = "\n".join(
    f"{name + ':':<20} {'PASS' if passed else 'FAIL'}"
    for name, passed in checks.items()
)
process_status = "ACCEPTED" if all(checks.values()) else "REJECTED"

failure_messages: dict[str, str] = {
    "Document ID": "Document ID must start with 'DOC-'.",
    "Document Title": "Document title must not be empty.",
    "Specialty": "Specialty must not be empty.",
    "Author Email": "Author email must contain '@' and end with '.com'.",
    "Word Count": "Word count is outside the allowed range.",
    "Confidence Score": (
        f"Confidence score must be between {MIN_CONFIDENCE_SCORE} "
        f"and {MAX_CONFIDENCE_SCORE}."
    ),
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

{"Document ID:":<20} {document_id}
{"Title:":<20} {document_title}
{"Specialty:":<20} {specialty}
{"Author Email:":<20} {author_email}

{"Word Count:":<20} {word_count:,}
{"Estimated Tokens:":<20} {estimated_tokens:,}
{"Token Limit:":<20} {MAX_DOCUMENT_TOKENS:,}
{"Confidence Score:":<20} {confidence_score:.2%}
{"Approved:":<20} {"Yes" if approved else "No"}

--------------------------------------------
VALIDATION RESULTS
--------------------------------------------

{validation_rows}

Process Status: {process_status}
{rejection_block}
"""
print(output)
