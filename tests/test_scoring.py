from websitepilot_community.scoring import score_website, score_lead


def test_score_website_penalizes_missing_phone_and_thin_content():
    html = "<html><title>ABC Electric</title><h1>Electrician</h1><a href='/contact'>Contact</a></html>"
    score = score_website(html, target_service="electrician", target_market="phoenix")

    assert score.total < 80
    assert "No obvious phone number found" in score.issues
    assert "Thin page content" in score.issues


def test_score_lead_prioritizes_poor_sites_with_clear_fit():
    result = score_lead(
        business_name="ABC Electric",
        domain="https://abcelectric.example",
        html="<html><h1>Electrical Repair</h1><p>Call us.</p></html>",
        niche="electrician",
        market="phoenix",
    )

    assert result.website_score.total <= 75
    assert result.priority in {"high", "medium"}
    assert result.sales_angle
