"""Phase 3 validation: deterministic AI matching scenarios.

These tests exercise the reusable matching path used by the live Gemini
outfit-matching flow against realistic detected-garment scenarios. They
do NOT call the Gemini API — they validate the deterministic ranking
logic that the live flow funnels analyzer output into.
"""

from lumeria_ai_fashion_mvp.states.ai_match_state import (
    match_products_to_outfit,
    DetectedItem,
)
from lumeria_ai_fashion_mvp.states.product_state import PRODUCTS


def _detected(category, description, color, material=""):
    return DetectedItem(
        category=category,
        description=description,
        color=color,
        material=material,
    )


def test_black_trousers_rank_trousers_first():
    detected = [
        _detected("bottom", "slim tailored black trouser", "black", "wool"),
    ]
    results = match_products_to_outfit(
        detected, ["black"], ["minimalist", "tailored"], PRODUCTS, limit=8
    )
    assert results, "Expected matches for black trousers"
    top = results[0]
    assert top["category"] == "Trousers", f"Top result not Trousers: {top}"
    # At least the first three should be Trousers (category anchor).
    top3_cats = [p["category"] for p in results[:3]]
    assert top3_cats.count("Trousers") >= 3, (
        f"Top 3 not Trousers-dominated: {top3_cats}"
    )


def test_black_sleeveless_jumpsuit_ranks_dresses_first():
    detected = [
        _detected("dress", "sleeveless black jumpsuit", "black", "crepe"),
    ]
    results = match_products_to_outfit(
        detected, ["black"], ["minimalist", "evening"], PRODUCTS, limit=8
    )
    assert results, "Expected matches for jumpsuit"
    top = results[0]
    assert top["category"] == "Dresses", f"Top result not Dresses: {top}"
    # Jumpsuit-tagged products should appear in the top results.
    jumpsuit_in_top = any(
        "jumpsuit" in p["name"].lower()
        or any("jumpsuit" in t.lower() for t in p["tags"])
        for p in results[:3]
    )
    assert jumpsuit_in_top, "Expected jumpsuit-tagged product in top 3"


def test_burgundy_hooded_jacket_ranks_outerwear_first():
    detected = [
        _detected(
            "outerwear", "burgundy hooded button jacket", "burgundy", "cotton"
        ),
    ]
    results = match_products_to_outfit(
        detected,
        ["burgundy", "red"],
        ["casual", "outerwear"],
        PRODUCTS,
        limit=8,
    )
    assert results, "Expected matches for hooded jacket"
    top = results[0]
    assert top["category"] == "Outerwear", f"Top result not Outerwear: {top}"
    # The burgundy or red hooded jacket should be among top 2.
    top2_names = " ".join(p["name"].lower() for p in results[:2])
    assert "hooded" in top2_names, (
        f"Expected hooded in top 2 names: {top2_names}"
    )


def test_black_top_ranks_tops_first():
    detected = [
        _detected("top", "black long-sleeve crew tee", "black", "cotton"),
    ]
    results = match_products_to_outfit(
        detected, ["black"], ["minimalist", "everyday"], PRODUCTS, limit=8
    )
    assert results, "Expected matches for black top"
    top = results[0]
    assert top["category"] in {"Tops", "Knitwear"}, (
        f"Top result not Tops/Knitwear: {top}"
    )
    top3_cats = [p["category"] for p in results[:3]]
    assert all(c in {"Tops", "Knitwear"} for c in top3_cats), (
        f"Top 3 should all be tops/knitwear: {top3_cats}"
    )


def test_platform_sandals_rank_footwear_first():
    detected = [
        _detected("shoes", "black platform slide sandal", "black", "leather"),
    ]
    results = match_products_to_outfit(
        detected, ["black"], ["summer", "minimalist"], PRODUCTS, limit=8
    )
    assert results, "Expected matches for platform sandals"
    top = results[0]
    assert top["category"] == "Footwear", f"Top result not Footwear: {top}"
    # Top result should specifically be a platform sandal.
    top_text = top["name"].lower() + " " + " ".join(top["tags"]).lower()
    assert "platform" in top_text or "sandal" in top_text, (
        f"Top footwear is not a platform sandal: {top}"
    )


def test_no_results_when_no_detected_items():
    results = match_products_to_outfit([], [], [], PRODUCTS)
    assert results == []


def test_full_outfit_returns_pieces_from_each_target_category():
    detected = [
        _detected("bottom", "black wide-leg trouser", "black", "crepe"),
        _detected("top", "black ribbed tank", "black", "cotton"),
        _detected("shoes", "black platform sandal", "black", "leather"),
    ]
    results = match_products_to_outfit(
        detected, ["black"], ["minimalist", "monochrome"], PRODUCTS, limit=8
    )
    cats = {p["category"] for p in results}
    assert "Trousers" in cats, (
        f"Trousers missing from full outfit results: {cats}"
    )
    assert ("Tops" in cats) or ("Knitwear" in cats), (
        f"No tops in results: {cats}"
    )
    assert "Footwear" in cats, (
        f"Footwear missing from full outfit results: {cats}"
    )


if __name__ == "__main__":
    test_black_trousers_rank_trousers_first()
    test_black_sleeveless_jumpsuit_ranks_dresses_first()
    test_burgundy_hooded_jacket_ranks_outerwear_first()
    test_black_top_ranks_tops_first()
    test_platform_sandals_rank_footwear_first()
    test_no_results_when_no_detected_items()
    test_full_outfit_returns_pieces_from_each_target_category()
    print("✓ All Phase 3 AI matching scenarios passed")