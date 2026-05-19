import pytest
from scopes.annoying import KEYWORDS_EN as ANNOYING_EN, KEYWORDS_FR as ANNOYING_FR
from scopes.saas import KEYWORDS_EN as SAAS_EN, KEYWORDS_FR as SAAS_FR
from scopes.physical import KEYWORDS_EN as PHYSICAL_EN, KEYWORDS_FR as PHYSICAL_FR
from scopes.freelance import KEYWORDS_EN as FREELANCE_EN, KEYWORDS_FR as FREELANCE_FR


@pytest.mark.parametrize("kw_en,kw_fr,min_en,min_fr", [
    (ANNOYING_EN, ANNOYING_FR, 9, 8),
    (SAAS_EN, SAAS_FR, 7, 4),
    (PHYSICAL_EN, PHYSICAL_FR, 7, 4),
    (FREELANCE_EN, FREELANCE_FR, 7, 4),
])
def test_keywords_not_empty(kw_en, kw_fr, min_en, min_fr):
    assert len(kw_en) >= min_en
    assert len(kw_fr) >= min_fr


@pytest.mark.parametrize("kw_en,kw_fr", [
    (ANNOYING_EN, ANNOYING_FR),
    (SAAS_EN, SAAS_FR),
    (PHYSICAL_EN, PHYSICAL_FR),
    (FREELANCE_EN, FREELANCE_FR),
])
def test_no_duplicates_within_scope(kw_en, kw_fr):
    combined = kw_en + kw_fr
    assert len(combined) == len(set(combined))


def test_scopes_have_no_cross_duplicates():
    all_keywords = (
        ANNOYING_EN + ANNOYING_FR
        + SAAS_EN + SAAS_FR
        + PHYSICAL_EN + PHYSICAL_FR
        + FREELANCE_EN + FREELANCE_FR
    )
    assert len(all_keywords) == len(set(all_keywords))
