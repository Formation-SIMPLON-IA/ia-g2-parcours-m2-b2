"""Starter tests for `anonymize_comments`.

Copy this file next to your own `anonymize.py` (rendu/<prenom>/), rename it
`test_anonymize.py`, then add your own cases.
"""
from anonymize import anonymize_comments


def test_anonymize_comments_email_phone_iban_are_masked() -> None:
    text = "Contact ashley@example.org, 310.727.4959, account ****3503."
    result = anonymize_comments(text)
    assert "ashley@example.org" not in result
    assert "310.727.4959" not in result
    assert "****3503" not in result


def test_anonymize_comments_text_without_pii_is_unchanged() -> None:
    text = "Strong results this quarter."
    assert anonymize_comments(text) == text
