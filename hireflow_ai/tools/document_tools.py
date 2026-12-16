
def check_document_completeness(
    document_type: str,
    extracted_text: str
) -> dict:
    """Check expected fields in extracted document text."""

    required_fields = {
        "resume": [
            "name",
            "email",
            "skills",
            "experience"
        ],
        "education_certificate": [
            "institution",
            "qualification",
            "year"
        ],
        "offer_letter": [
            "employee",
            "job title",
            "joining date"
        ]
    }

    document_type = document_type.lower().strip()

    if document_type not in required_fields:
        return {
            "status": "unsupported",
            "message": "Unsupported document type."
        }

    if not extracted_text or not extracted_text.strip():
        return {
            "status": "error",
            "message": "No readable document text provided."
        }

    text = extracted_text.lower()

    expected = required_fields[document_type]

    present = [
        field for field in expected
        if field in text
    ]

    missing = [
        field for field in expected
        if field not in text
    ]

    return {
        "status": "checked",
        "document_type": document_type,
        "present_fields": present,
        "missing_fields": missing,
        "completeness": (
            "complete" if not missing else "incomplete"
        )
    }
