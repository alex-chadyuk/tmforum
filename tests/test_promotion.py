import pytest
from tmforum import (
    AttachmentRefOrValue,
    EntityRef,
    Promotion,
    PromotionAction,
    PromotionCriteria,
    PromotionCriteriaGroup,
    PromotionPattern,
    Quantity,
    TimePeriod,
)

BASE = "https://mycsp.com:8080/tmf-api/promotionManagement/v4"


@pytest.fixture
def promotion_dict():
    return {
        "@type": "Promotion",
        "@baseType": "Entity",
        "@schemaLocation": "https://mycsp.com:8080/tmf-api/promotionManagement/v4/schema/promotion.json",
        "id": "1001",
        "href": f"{BASE}/promotion/1001",
        "name": "Summer Gold Bonus",
        "description": "Extra data for Gold plan subscribers over the summer",
        "promotionType": "Award",
        "lifecycleStatus": "release",
        "lastUpdate": "2026-06-01T08:00:00.000Z",
        "validFor": {
            "startDateTime": "2026-06-01T00:00:00.000Z",
            "endDateTime": "2026-08-31T23:59:59.000Z",
        },
        "attachment": [
            {
                "@type": "AttachmentRefOrValue",
                "@referredType": "Attachment",
                "id": "4aafacbd-11ff-4dc8-b445-305f2215715f",
                "href": "http://host/Attachment/4aafacbd-11ff-4dc8-b445-305f2215715f",
                "attachmentType": "video",
                "description": "Promotion banner",
                "mimeType": "image/png",
                "url": "http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f",
                "size": {"amount": 300.0, "units": "KB"},
            }
        ],
        "pattern": [
            {
                "@type": "PromotionPattern",
                "id": "p1",
                "name": "Gold subscribers",
                "description": "Gold plan subscribers topping up at least 20",
                "priority": 1,
                "criteriaGroupLogicalRelationship": "AND",
                "validFor": {"startDateTime": "2026-06-01T00:00:00.000Z"},
                "criteriaGroup": [
                    {
                        "@type": "PromotionCriteriaGroup",
                        "id": "g1",
                        "groupName": "eligibility",
                        "criteriaLogicalRelationship": "AND",
                        "criteria": [
                            {
                                "@type": "PromotionCriteria",
                                "id": "c1",
                                "criteriaParameter": "productOffering",
                                "criteriaOperator": "=",
                                "criteriaValue": "Gold",
                            },
                            {
                                "@type": "PromotionCriteria",
                                "id": "c2",
                                "criteriaParameter": "topUpAmount",
                                "criteriaOperator": ">=",
                                "criteriaValue": "20",
                            },
                        ],
                    }
                ],
                "action": [
                    {
                        "@type": "PromotionAction",
                        "id": "a1",
                        "actionType": "data (GB)",
                        "actionValue": "5",
                    },
                    {
                        "@type": "PromotionAction",
                        "id": "a2",
                        "actionType": "an existing offering",
                        "actionEntityRef": {
                            "@type": "EntityRef",
                            "@referredType": "ProductOffering",
                            "id": "9085",
                            "href": "http://host/productOffering/9085",
                            "name": "Streaming add-on",
                        },
                    },
                ],
            }
        ],
    }


def test_promotion_instantiates_classes(promotion_dict):
    promotion = Promotion.from_dict(promotion_dict, strict=True)

    assert isinstance(promotion, Promotion)
    assert isinstance(promotion.validFor, TimePeriod)
    assert isinstance(promotion.attachment[0], AttachmentRefOrValue)
    assert isinstance(promotion.attachment[0].size, Quantity)
    pattern = promotion.pattern[0]
    assert isinstance(pattern, PromotionPattern)
    assert pattern.priority == 1
    assert isinstance(pattern.validFor, TimePeriod)
    assert isinstance(pattern.criteriaGroup[0], PromotionCriteriaGroup)
    assert all(
        isinstance(criteria, PromotionCriteria)
        for criteria in pattern.criteriaGroup[0].criteria
    )
    assert pattern.criteriaGroup[0].criteria[1].criteriaOperator == ">="
    assert all(isinstance(action, PromotionAction) for action in pattern.action)
    assert pattern.action[0].actionEntityRef is None
    assert isinstance(pattern.action[1].actionEntityRef, EntityRef)
    assert pattern.action[1].actionEntityRef.id == "9085"


def test_promotion_defaults_to_empty_lists():
    promotion = Promotion()

    assert promotion.attachment == []
    assert promotion.pattern == []
    assert PromotionPattern().action == []
    assert PromotionPattern().criteriaGroup == []
    assert PromotionCriteriaGroup().criteria == []


def test_promotion_rejects_non_list_pattern():
    with pytest.raises(ValueError):
        Promotion(pattern=PromotionPattern(name="not a list"))


def test_promotion_to_dict_round_trip(promotion_dict):
    result = Promotion.from_dict(promotion_dict).to_dict()

    assert result["@type"] == "Promotion"
    assert "@baseType" not in result
    assert result["@schemaLocation"] == promotion_dict["@schemaLocation"]
    assert result["id"] == "1001"
    assert result["href"] == f"{BASE}/promotion/1001"
    assert result["promotionType"] == "Award"
    assert result["lifecycleStatus"] == "release"
    assert result["validFor"]["endDateTime"] == "2026-08-31T23:59:59.000Z"
    assert result["attachment"][0]["@type"] == "AttachmentRefOrValue"
    assert result["attachment"][0]["@referredType"] == "Attachment"
    assert result["attachment"][0]["size"]["amount"] == 300.0
    pattern = result["pattern"][0]
    assert pattern["@type"] == "PromotionPattern"
    assert pattern["priority"] == 1
    assert pattern["criteriaGroupLogicalRelationship"] == "AND"
    group = pattern["criteriaGroup"][0]
    assert group["@type"] == "PromotionCriteriaGroup"
    assert group["criteria"][0]["@type"] == "PromotionCriteria"
    assert group["criteria"][0]["criteriaValue"] == "Gold"
    assert pattern["action"][0]["@type"] == "PromotionAction"
    assert pattern["action"][0]["actionValue"] == "5"
    assert pattern["action"][1]["actionEntityRef"]["@type"] == "EntityRef"
    assert pattern["action"][1]["actionEntityRef"]["@referredType"] == (
        "ProductOffering"
    )


def test_promotion_resource_path(context):
    assert Promotion.get_resource_path(context) == (
        "https://host:port/tmf-api/promotionManagement/v4/promotion"
    )


def test_promotion_crud_uses_resource_path(backend, context, promotion_dict):
    backend.body = promotion_dict

    promotion = Promotion.from_id("1001", context)

    assert backend.calls == [
        ("GET", f"{context.api_base_url}/promotionManagement/v4/promotion/1001")
    ]
    assert isinstance(promotion, Promotion)
    assert promotion.pattern[0].action[1].actionEntityRef.name == "Streaming add-on"
