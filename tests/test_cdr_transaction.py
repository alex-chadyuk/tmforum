import pytest
from tmforum import (
    Cdr,
    CdrDirectionType,
    CdrStatusType,
    CdrTransaction,
    CdrTransactionInitialStateType,
    CdrTransactionItem,
    CdrTransactionItemStateType,
    CdrTransactionStateType,
    ChannelRef,
    CustomerBillRef,
    ItemActionType,
    Money,
    Note,
    PartyRef,
    PaymentRef,
    ProductRef,
    RatedCdr,
    RelatedChannel,
    RelatedPartyRefOrPartyRoleRef,
    StringCharacteristic,
)

BASE = "https://mycsp.com:8080/tmf-api"


def _party(party_id, name, role="distributor"):
    return {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": role,
        "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": f"{BASE}/partyManagement/v5/organization/{party_id}",
            "id": party_id,
            "name": name,
            "@referredType": "Organization",
        },
    }


@pytest.fixture
def cdr_transaction_dict():
    """Based on the TMF735 v5.0.0 cdr_transaction_list_example_response example."""
    return {
        "@type": "CdrTransaction",
        "@baseType": "Entity",
        "@schemaLocation": f"{BASE}/schemas/BusinessPartner/CdrTransaction.schema.json",
        "id": "1810",
        "href": f"{BASE}/cdrTransactionManagement/v5/cdrTransaction/1810",
        "description": "the transaction of MyFirstPartner revenue share",
        "relatedParty": [
            _party("2777", "MyFirstPartner"),
            _party("2779", "Mobi Service Providor", role="revenueSharingModelOwner"),
        ],
        "state": "charged",
        "requestedInitialState": "charged",
        "creationDate": "2026-02-01T09:00:00.000Z",
        "completionDate": "2026-03-01T09:00:00.000Z",
        "channel": [
            {
                "@type": "RelatedChannel",
                "role": "revenueSharingDepartment",
                "channel": {
                    "@type": "ChannelRef",
                    "href": f"{BASE}/channelManagement/v5/channel/1777",
                    "id": "1777",
                    "name": "revenue sharing department",
                    "@referredType": "Channel",
                },
            }
        ],
        "note": [
            {
                "@type": "Note",
                "id": "n1",
                "author": "billing",
                "date": "2026-02-01T09:00:00.000Z",
                "text": "February revenue share",
            }
        ],
        "transactionItem": [
            {
                "@type": "CdrTransactionItem",
                "state": "billed",
                "id": "18101",
                "action": "add",
                "cdr": [
                    {
                        "@type": "Cdr",
                        "cdrDate": "2020-09-21T09:13:16-07:00",
                        "description": "Mobile handset 2023 distribution price",
                        "status": "charged",
                        "id": "181011",
                        "cdrType": "revenue share",
                        "cdrDirectionType": "charge",
                        "cdrCharacteristic": [
                            {
                                "@type": "StringCharacteristic",
                                "name": "region",
                                "valueType": "String",
                                "value": "EMEA",
                            }
                        ],
                        "relatedParty": _party("2777", "MyFirstPartner"),
                        "isBilled": True,
                        "isTaxExempt": False,
                        "productRef": {
                            "@type": "ProductRef",
                            "href": f"{BASE}/productInventory/v5/product/7810",
                            "id": "7810",
                            "name": "Mobile handset 2023 product of MyFirstPartner",
                            "@referredType": "Product",
                        },
                        "taxExcludedRatingAmount": {"unit": "USD", "value": 0.0},
                        "taxIncludedRatingAmount": {"unit": "USD", "value": 0.0},
                        "taxRate": 0.2,
                        "amount": {"unit": "USD", "value": 50000.0},
                        "ratedCdr": [
                            {
                                "@type": "RatedCdr",
                                "isBilled": True,
                                "offerTariffType": "flat",
                                "ratingAmountType": "total",
                                "ratingDate": "2026-02-01T09:00:00.000Z",
                                "isTaxExempt": False,
                                "productRef": {
                                    "@type": "ProductRef",
                                    "id": "7810",
                                    "@referredType": "Product",
                                },
                                "taxExcludedRatingAmount": {
                                    "unit": "USD",
                                    "value": 50000.0,
                                },
                                "taxIncludedRatingAmount": {
                                    "unit": "USD",
                                    "value": 60000.0,
                                },
                                "taxRate": 0.2,
                            }
                        ],
                    }
                ],
                "relatedParty": _party("2777", "MyFirstPartner"),
                "bill": [
                    {
                        "@type": "CustomerBillRef",
                        "href": f"{BASE}/customerBill/v5/customerBill/2001",
                        "id": "2001",
                        "name": "Customer 202302 bill of MyFirstPartner",
                        "@referredType": "CustomerBill",
                    }
                ],
                "payment": [
                    {
                        "@type": "PaymentRef",
                        "href": f"{BASE}/payment/v5/payment/5001",
                        "id": "5001",
                        "name": "Customer 202302 bill payment of MyFirstPartner",
                        "@referredType": "Payment",
                    }
                ],
            }
        ],
    }


def test_cdr_transaction_instantiates_classes(cdr_transaction_dict):
    transaction = CdrTransaction.from_dict(cdr_transaction_dict, strict=True)

    assert isinstance(transaction, CdrTransaction)
    assert transaction.state is CdrTransactionStateType.CHARGED
    assert transaction.requestedInitialState is CdrTransactionInitialStateType.CHARGED
    assert all(
        isinstance(party, RelatedPartyRefOrPartyRoleRef)
        for party in transaction.relatedParty
    )
    assert isinstance(transaction.relatedParty[1].partyOrPartyRole, PartyRef)
    assert isinstance(transaction.channel[0], RelatedChannel)
    assert isinstance(transaction.channel[0].channel, ChannelRef)
    assert isinstance(transaction.note[0], Note)

    item = transaction.transactionItem[0]
    assert isinstance(item, CdrTransactionItem)
    assert item.id == "18101"
    assert item.action is ItemActionType.ADD
    assert item.state is CdrTransactionItemStateType.BILLED
    assert isinstance(item.relatedParty, RelatedPartyRefOrPartyRoleRef)
    assert isinstance(item.bill[0], CustomerBillRef)
    assert isinstance(item.payment[0], PaymentRef)

    cdr = item.cdr[0]
    assert isinstance(cdr, Cdr)
    assert cdr.status is CdrStatusType.CHARGED
    assert cdr.cdrDirectionType is CdrDirectionType.CHARGE
    assert isinstance(cdr.cdrCharacteristic[0], StringCharacteristic)
    assert cdr.cdrCharacteristic[0].value == "EMEA"
    assert isinstance(cdr.relatedParty, RelatedPartyRefOrPartyRoleRef)
    assert isinstance(cdr.relatedParty.partyOrPartyRole, PartyRef)
    assert isinstance(cdr.productRef, ProductRef)
    assert isinstance(cdr.amount, Money)
    assert isinstance(cdr.taxIncludedRatingAmount, Money)
    assert cdr.taxRate == 0.2

    rated = cdr.ratedCdr[0]
    assert isinstance(rated, RatedCdr)
    assert isinstance(rated.productRef, ProductRef)
    assert isinstance(rated.taxIncludedRatingAmount, Money)
    assert rated.taxIncludedRatingAmount.value == 60000.0


def test_cdr_transaction_keeps_example_only_fields(cdr_transaction_dict):
    """The spec examples carry `description` and `cdr.id`, which no schema declares."""
    transaction = CdrTransaction.from_dict(cdr_transaction_dict)
    result = transaction.to_dict()

    assert result["description"] == "the transaction of MyFirstPartner revenue share"
    assert result["transactionItem"][0]["cdr"][0]["id"] == "181011"


def test_cdr_transaction_defaults_to_empty_lists():
    transaction = CdrTransaction()

    assert transaction.relatedParty == []
    assert transaction.channel == []
    assert transaction.note == []
    assert transaction.transactionItem == []
    assert transaction.requestedInitialState is None
    assert CdrTransactionItem().cdr == []
    assert CdrTransactionItem().bill == []
    assert CdrTransactionItem().payment == []
    assert Cdr().cdrCharacteristic == []
    assert Cdr().ratedCdr == []


def test_cdr_transaction_rejects_non_list_transaction_item():
    with pytest.raises(ValueError):
        CdrTransaction(transactionItem=CdrTransactionItem(id="not a list"))


def test_cdr_transaction_to_dict_round_trip(cdr_transaction_dict):
    result = CdrTransaction.from_dict(cdr_transaction_dict).to_dict()

    assert result["@type"] == "CdrTransaction"
    assert result["@schemaLocation"] == cdr_transaction_dict["@schemaLocation"]
    assert result["id"] == "1810"
    assert result["href"] == cdr_transaction_dict["href"]
    assert result["state"] == "charged"
    assert result["requestedInitialState"] == "charged"
    assert result["relatedParty"][0]["@type"] == "RelatedPartyRefOrPartyRoleRef"
    assert result["relatedParty"][0]["partyOrPartyRole"]["@type"] == "PartyRef"
    assert result["relatedParty"][0]["partyOrPartyRole"]["@referredType"] == (
        "Organization"
    )
    assert result["channel"][0]["@type"] == "RelatedChannel"
    assert result["channel"][0]["channel"]["@type"] == "ChannelRef"
    assert result["note"][0]["@type"] == "Note"

    item = result["transactionItem"][0]
    assert item["@type"] == "CdrTransactionItem"
    assert item["action"] == "add"
    assert item["state"] == "billed"
    assert item["relatedParty"]["@type"] == "RelatedPartyRefOrPartyRoleRef"
    assert item["bill"][0]["@type"] == "CustomerBillRef"
    assert item["bill"][0]["@referredType"] == "CustomerBill"
    assert item["payment"][0]["@type"] == "PaymentRef"

    cdr = item["cdr"][0]
    assert cdr["@type"] == "Cdr"
    assert cdr["status"] == "charged"
    assert cdr["cdrDirectionType"] == "charge"
    assert cdr["cdrCharacteristic"][0]["@type"] == "StringCharacteristic"
    assert cdr["cdrCharacteristic"][0]["value"] == "EMEA"
    assert cdr["productRef"]["@type"] == "ProductRef"
    assert cdr["amount"]["unit"] == "USD"
    assert cdr["amount"]["value"] == 50000.0
    assert cdr["taxRate"] == 0.2
    assert cdr["ratedCdr"][0]["@type"] == "RatedCdr"
    assert cdr["ratedCdr"][0]["taxIncludedRatingAmount"]["value"] == 60000.0


def test_cdr_transaction_resource_path(context):
    assert CdrTransaction.get_resource_path(context) == (
        "https://host:port/tmf-api/cdrTransactionManagement/v5/cdrTransaction"
    )


def test_cdr_transaction_crud_uses_resource_path(
    backend, context, cdr_transaction_dict
):
    backend.body = cdr_transaction_dict

    transaction = CdrTransaction.from_id("1810", context)

    assert backend.calls == [
        (
            "GET",
            f"{context.api_base_url}/cdrTransactionManagement/v5/cdrTransaction/1810",
        )
    ]
    assert isinstance(transaction, CdrTransaction)
    assert transaction.transactionItem[0].cdr[0].productRef.id == "7810"
