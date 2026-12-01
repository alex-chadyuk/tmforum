# Changelog

All notable changes to the [`tmforum`](https://pypi.org/project/tmforum/) package are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org/) (0.x — API may change between minor versions).

## 0.34.0 — 2026-12-01

Source spec: TMF937 Open Gateway Product Usage v5.0.0.

First coverage of the Open Gateway Product Usage API. Its only REST resource,
`exportJob` (GET only), was missing. The spec describes `OpenGatewayExportJob` as
extending the generic ExportJob, so it subclasses the existing TMF634 `ExportJob`, the
same way the TMF936 `OpenGateway*` classes subclass their base entities. Notes on the
spec:

- `contentType` (`application/gzip`) and `path` (`/productUsage`) are single-value
  inline enums. They stay `str`, as on `ExportJob`.
- `status` allows only `Succeeded`, which `JobStateType.SUCCEEDED` already covers, so
  the inherited `JobStateType` is reused.
- `errorLog` is inherited from `ExportJob` although TMF937 does not declare it. It
  defaults to `None` and is not emitted by `to_dict`.

### Added

- `OpenGatewayExportJob(ExportJob)` with the new field `signature` (JWS of the
  exported file). REST path `openGatewayProductUsage/v5/exportJob`.

## 0.33.0 — 2026-11-19

Source spec: TMF735 CDR Transaction Management v5.0.0.

First coverage of the CDR Transaction Management API. Its only REST resource,
`CdrTransaction`, was missing. The spec's `servers:` is the `https://serverRoot`
placeholder and its example hrefs disagree (`CdrTransactionManagement/v5/CdrTransaction`,
`cDRTransaction/v5/cDRTransaction`), so the path uses the majority domain in TMF's usual
camelCase with the resource name from `paths:`. Notes on the spec:

- `CdrCharacteristic` is `allOf: [Characteristic]` with no fields of its own, so
  `Cdr.cdrCharacteristic` is typed `List[Characteristic]` and items resolve to their
  concrete `@type` (e.g. `StringCharacteristic`). No `CdrCharacteristic` class is added.
- `Cdr.relatedParty`, `Cdr.cdrDirectionType` and `CdrTransactionItem.relatedParty` carry
  `minItems: 1` but are plain `$ref`s, and the examples send single objects, so they are
  singular.
- `requestedInitialState` declares `default: created`, which is not one of its enum's
  values; it defaults to `None`.
- The examples send `description` on `CdrTransaction` and `id` on `Cdr`, which no schema
  declares. They are not fields; `from_dict` keeps them in `extra_attributes`, so they
  round-trip.

### Added

- `CdrTransaction` (CRUD, `cdrTransactionManagement/v5/cdrTransaction`). Fields: `id`,
  `href`, `relatedParty`, `state`, `requestedInitialState`, `cancellationDate`,
  `cancellationReason`, `channel` (`RelatedChannel`), `note`, `transactionItem`,
  `creationDate`, `completionDate`.
- `CdrTransactionItem`: `id`, `action` (`ItemActionType`), `cdr`, `relatedParty`, `bill`
  (`CustomerBillRef`), `payment` (`PaymentRef`), `state`.
- `Cdr`: `cdrDate`, `description`, `status`, `cdrType`, `cdrCharacteristic`,
  `cdrDirectionType`, `relatedParty`, `ratedCdr`, `amount`, plus the rating fields of
  `RatedCdr`.
- `RatedCdr`: `isBilled`, `offerTariffType`, `ratingAmountType`, `ratingDate`,
  `isTaxExempt`, `productRef`, `taxExcludedRatingAmount`, `taxIncludedRatingAmount`,
  `taxRate`.
- Enums `CdrDirectionType`, `CdrStatusType`, `CdrTransactionInitialStateType`,
  `CdrTransactionItemStateType`, `CdrTransactionStateType`.

## 0.32.0 — 2026-10-13

Source spec: TMF671 Promotion Management v4.1.0 (Swagger 2.0; no v5 spec is available).

First coverage of the Promotion Management API. Its only REST resource, `Promotion`, was
missing; `PromotionRef`, `AttachmentRefOrValue`, `TimePeriod` and `EntityRef` were already
present. The spec defines no enums: `promotionType`, `lifecycleStatus`, `criteriaOperator`
and `actionType` list only suggested values, so they are plain strings. Fields the spec marks
required are `Optional`, as everywhere else in the SDK.

### Added

- `Promotion` (CRUD, `promotionManagement/v4/promotion`). Fields: `id`, `href`, `name`,
  `description`, `promotionType`, `lifecycleStatus`, `lastUpdate`, `validFor`,
  `attachment` (`AttachmentRefOrValue`), `pattern`.
- `PromotionPattern` — `id`, `name`, `description`, `priority`,
  `criteriaGroupLogicalRelationship`, `validFor`, `action`, `criteriaGroup`.
- `PromotionCriteriaGroup` — `id`, `groupName`, `criteriaLogicalRelationship`, `criteria`.
- `PromotionCriteria` — `id`, `criteriaOperator`, `criteriaParameter`, `criteriaValue`.
- `PromotionAction` — `id`, `actionType`, `actionValue`, `actionEntityRef` (`EntityRef`).

## 0.31.0 — 2026-09-24

Source spec: TMF621 Trouble Ticket v5.0.1.

First coverage of the Trouble Ticket API. Both of its REST resources were missing:
`TroubleTicket`, the record of an issue tracked by a trouble ticket system, and
`TroubleTicketSpecification`, the template it is based on. `TroubleTicketStatusType`
(added with TMF717) and the attachment, party, channel, note, characteristic and
related-entity structures they embed were already present. All 28 `TroubleTicket` and
`TroubleTicketSpecification` example payloads in the spec parse in strict mode and lose no
keys on output.

### Added

- `TroubleTicket` (CRUD, `troubleTicket/v5/troubleTicket`). Fields: `id`, `href`, `name`,
  `description`, `severity`, `ticketType`, `priority`, `status`, `statusChangeDate`,
  `statusChangeReason`, `creationDate`, `lastUpdate`, `requestedResolutionDate`,
  `expectedResolutionDate`, `resolutionDate`, `channel`, `troubleTicketSpecification`,
  `attachment` (`Attachment` or `AttachmentRef`), `externalIdentifier`, `note`,
  `relatedEntity`, `relatedParty`, `statusChangeHistory`, `troubleTicketRelationship`,
  `troubleTicketCharacteristic`.
- `TroubleTicketSpecification` (CRUD, `troubleTicket/v5/troubleTicketSpecification`).
  Fields: `id`, `href`, `name`, `description`, `lifecycleStatus`, `version`,
  `creationDate`, `lastUpdate`, `validFor`, `specCharacteristic`, `relatedParty`.
- `StatusChange` — `status` (`TroubleTicketStatusType`), `statusChangeDate`,
  `statusChangeReason`.
- `TroubleTicketRelationship` (an `EntityRef` to another trouble ticket, with
  `relationshipType`) and `TroubleTicketSpecificationRef` (with `version`).

## 0.30.0 — 2026-09-12

`Entity.from_dict` was rewritten after an audit of its edge cases. It used to crash on
several shapes real servers send (a list where a single value is declared, an unhashable
`@type`, a non-dict body), lose data silently (vendor `@type`s, unknown keys, the wrong
member of a union), and abort a whole payload when one nested object failed its class
validator — 28 of the 535 example payloads in the TM Forum specs could not be parsed at
all. Parsing is now lenient by default and reports what it cannot map, keeps every
payload key, and is roughly 40x faster.

### Added

- Strict mode: `Entity.from_dict(data, strict=True)` raises the new `FromDictError`
  (a `ValueError`) naming the field path, e.g. `Product.productPrice[0]`, wherever lenient
  parsing would keep a raw value and warn.
- `Context.strict_parsing` applies strict mode to the CRUD helpers.
- `Entity.extra_attributes`: payload keys with no matching field (vendor extensions,
  `@schemaLocation` on a class without the field) are kept there and emitted again by
  `to_dict`, so a payload survives a round trip unchanged. It is not a dataclass field, so
  `==` ignores it and `dataclasses.replace` does not carry it over.
- `@baseType` fallback: an object whose `@type` is unknown but whose `@baseType` names an
  entity class parses as that class and keeps its own `@type` and `@baseType` on output.

### Changed

- **Breaking:** values that cannot be mapped are kept as they came and reported as a
  warning on the `tmforum` logger, instead of crashing, being dropped or passing silently.
  This covers a list for a non-list field (`AttributeError` before), a dict or scalar for a
  list field (`ValueError` before), a scalar where an object is declared, an object where a
  scalar or enum is declared, and an unknown `@type` in a list (dropped in 0.29.1).
- **Breaking:** a nested object rejected by its own `__post_init__` validator no longer
  aborts the payload; it is kept as a raw dict and reported. A top-level object still
  raises.
- **Breaking:** the `WARNING!  Unknown entity type ...` print is gone; parsing now logs on
  the `tmforum` logger (warnings for unmappable values, debug for unknown enum values,
  `@baseType` fallbacks and rejected union candidates).
- **Breaking:** an untyped object in a union field is matched to the member that covers the
  most payload keys, declaration order breaking ties, and is retried with the next member
  when one rejects it. Lists used to take the last member that parsed, losing the subtype's
  own fields (a `Task` in `Process.task` became a `TaskRef`).
- **Breaking:** `to_dict` emits unknown payload keys and, for a vendor subtype, the wire
  `@type`/`@baseType`.
- **Breaking:** `dict` and `Any` fields (`ObjectCharacteristic.value`,
  `ProductOfferingPriceTable.tableConfig`) keep free-form objects as dicts; a `@type` inside
  them is no longer turned into an entity.
- **Breaking:** `List[<enum>]` items are converted to enum members; an explicit `null` for a
  list field gives the field's default (`[]`, or `None` where that is the default); lists
  are always new list objects rather than the payload's own.
- **Breaking:** `from_dict` raises `TypeError` for a non-dict payload, and on the `Entity`
  base class when `@type` names no entity class.
- **Breaking:** CRUD helpers no longer build blank entities from error bodies. `from_id`
  returns `None`, `read`/`update` return the entity unchanged, `create` logs an error and
  returns the raw response, `query_get` keeps an item it cannot parse in place instead of
  turning the whole page into raw dicts, and `check_availability` returns a non-list
  response unchanged.

### Fixed

- `@schemaLocation` and `@targetProductOrderItemSchema` are read back into
  `_schema_location` and `_target_product_order_item_schema`; `to_dict` emitted them but
  `from_dict` ignored them, so they were lost on every round trip.
- Parsing the 535 spec example payloads now loses none of their 493 previously dropped keys
  and raises none of the 28 previous exceptions.

### Performance

- Type hints are resolved once per class instead of twice per object: about 40x faster
  (1.12 ms to 0.03 ms per payload over the spec corpus).

### Notes

- Lenient mode can leave a raw dict, list or scalar in a typed field; read
  `extra_attributes` and the warnings if you need certainty, or use strict mode.
- On `Target*Schema` objects TM Forum puts the target schema's name in `@type`, and TMF936
  sends an object for `@targetProductOrderItemSchema` where the SDK declares a string.
  Both are kept raw, so they warn and fail strict mode.
- Creating a `Context` sets the `tmforum` logger to DEBUG with a stream handler, so parse
  messages become visible once one exists.

## 0.29.1 — 2026-09-11

### Fixed

- `Entity.from_dict` no longer corrupts a list field that contains an item it cannot
  parse: an item whose `"@type"` names no `Entity` class of the module, or an untyped item
  of a `List[Union[A, B]]` field that no member parses. Such an item was dropped only when
  nothing before it in the list had parsed; otherwise the previously parsed item was
  appended again in its place, silently. It is now always dropped, and each dropped item
  prints the `WARNING!  Unknown entity type` message.

## 0.29.0 — 2026-09-11

Source spec: TMF701 Process Management v5.0.0.

First coverage of the Process Management API. All four of its REST resources were
missing: `Process` and `Task`, which track the execution of a business or technical
process, and the `ProcessSpecification` and `TaskSpecification` templates they are
instantiated from. The characteristic, attachment, party, channel, policy and
related-entity structures they embed were already present.

### Added

- `Process` (CRUD, `processManagement/v5/process`). Fields: `id`, `href`, `name`,
  `description`, `state`, `creationDate`, `requestedStartDate`, `startDate`,
  `requestedCompletionDate`, `completionDate`, `processSpecification`, `channel`,
  `externalIdentifier`, `processCharacteristic`, `processRelationship`, `task` (`Task` or
  `TaskRef`), `relatedEntity`, `relatedParty`.
- `Task` (CRUD, `processManagement/v5/task`). Fields: `id`, `href`, `name`,
  `description`, `taskType`, `priority`, `isMandatory`, `state`, `startDate`,
  `completionDate`, `taskSpecification`, `parentProcess`, `channel`,
  `taskCharacteristic`, `taskRelationship`, `relatedProcess`, `relatedEntity`,
  `relatedParty`.
- `ProcessSpecification` (CRUD, `processManagement/v5/processSpecification`). Fields:
  `id`, `href`, `name`, `description`, `version`, `lifecycleStatus`, `lastUpdate`,
  `validFor`, `processSpecificationCharacteristic`, `processSpecificationRelationship`,
  `processSpecificationPolicy`, `taskSpecification`, `channel`, `relatedParty`,
  `attachment`.
- `TaskSpecification` (CRUD, `processManagement/v5/taskSpecification`). Fields: `id`,
  `href`, `name`, `description`, `version`, `taskType`, `lifecycleStatus`, `lastUpdate`,
  `validFor`, `taskSpecificationCharacteristic`, `taskSpecificationRelationship`,
  `relatedProcessSpecification`, `taskSpecificationPolicy`, `channel`, `relatedParty`,
  `attachment`.
- `FlowCharacteristic` — `modality`, `isPopulated`, `characteristic`.
- `FlowCharacteristicSpecification` — `modality`, `characteristicSpecification`.
- `ProcessRelationship` (`relationshipType`, `process`),
  `ProcessSpecificationRelationship` (`relationshipType`, `processSpecification`) and
  `TaskSpecificationRelationship` (`relationshipType`, `taskSpecification`).
- `RelatedProcess` (`role`, `process`) and `RelatedProcessSpecification` (`role`,
  `processSpecification`).
- `BooleanCharacteristicValueSpecification` (`value: bool`) and
  `BooleanArrayCharacteristicValueSpecification` (`value: List[bool]`), the two typed
  `CharacteristicValueSpecification` subtypes that were missing.
- `FlowStateType` enum — `ready`, `planned`, `active`, `withdrawn`, `terminated`,
  `failed`, `completed`, `other`.
- Refs: `ProcessRef`, `ProcessSpecificationRef` (with `version`), `TaskRef`,
  `TaskSpecificationRef` (with `version`), `TaskRelationship` (with `relationshipType`).

### Fixed

- A `characteristicValueSpecification` item with `"@type":
  "BooleanCharacteristicValueSpecification"` or
  `"BooleanArrayCharacteristicValueSpecification"` now deserializes. Before, `from_dict`
  dropped it with a printed warning when it came first in the list, and otherwise silently
  replaced it with a copy of the preceding item.

### Notes

- `Process.externalIdentifier` is a single `ExternalIdentifier`, as in all three TMF701
  schema variants, not the `List[ExternalIdentifier]` used by other resources. A payload
  carrying an array there makes `from_dict` raise `AttributeError`.
- Resource paths use `processManagement/v5`, the domain segment of the spec's example
  `href`s; the spec's `servers` entry reads `tmf-api/process/v5`.
- `TaskRelationship` derives from `EntityRef`, as in the spec, so it carries `id`, `href`,
  `name` and `@referredType` (default `Task`).
- The spec's `TaskRefOrValue` and `PartyRefOrPartyRoleRef` oneOfs are typed
  `Union[Task, TaskRef]` and `Union[PartyRef, PartyRoleRef]`, without wrapper classes.
- Not included: `CharacteristicSpecification.@valueSchemaLocation` (see 0.28.0), and the
  event, hub, `_EVO` and `_RES` schemas.
- Field sets are the union of the base, `_FVO` and `_MVO` schemas.

## 0.28.0 — 2026-09-11

Source spec: TMF921 Intent Management v5.0.0.

First coverage of the Intent Management API. `Intent` existed only as a
`NotImplementedError` placeholder that raised on construction; it is now a real dataclass,
joined by the other two REST resources of TMF921, `IntentSpecification` and the
`IntentReport` sub-resource, and by the expression types that carry an intent's
ontology-encoded content. The characteristic, attachment, party, relationship and
specification structures they embed were already present.

### Added

- `Intent` (CRUD, `intentManagement/v5/intent`) — replaces the placeholder. Fields: `id`,
  `href`, `name`, `description`, `version`, `priority`, `context`, `isBundle`,
  `lifecycleStatus`, `creationDate`, `lastUpdate`, `statusChangeDate`, `validFor`,
  `expression`, `intentSpecification` (`IntentSpecificationRef`), `intentRelationship`
  (`EntityRelationship`), `characteristic`, `relatedParty`, `attachment`.
- `Intent.get_intent_reports(context, query=None)`, `Intent.get_intent_report(report_id,
  context)` and `Intent.delete_intent_report(report_id, context)` — access to the
  `/intent/{id}/intentReport` sub-resource, whose path depends on the parent intent's id
  and so cannot be expressed as a static `get_resource_path`.
- `ProbeIntent` — subtype of `Intent` with the same fields and resource path; emits
  `@baseType: Intent`.
- `IntentReport` — report to the intent owner on an intent's status, without CRUD of its
  own (see above). Fields: `id`, `href`, `name`, `description`, `creationDate`,
  `validFor`, `expression`, `intent` (`Intent` or `IntentRef`).
- `IntentSpecification` (CRUD, `intentManagement/v5/intentSpecification`) — template
  from which intents are instantiated. Fields: `id`, `href`, `name`, `description`,
  `version`, `isBundle`, `lifecycleStatus`, `lastUpdate`, `validFor`,
  `expressionSpecification`, `targetEntitySchema`, `specCharacteristic`,
  `intentSpecRelationship`, `entitySpecRelationship`, `constraint`, `relatedParty`,
  `attachment`.
- `IntentExpression` (`iri`) with subtypes `JsonLdExpression` and `TurtleExpression`
  (`expressionValue`).
- `ExpressionSpecification` — `expressionLanguage`, `iri`.
- Refs: `IntentSpecificationRelationship` (with `role`, `relationshipType`, `validFor`).

### Changed

- `Product.intent` and `Service.intent` (`Intent` or `IntentRef`) now deserialize a
  payload with `"@type": "Intent"` instead of raising `NotImplementedError`.

### Fixed

- `Entity.from_dict` no longer raises `TypeError` for a single-valued `Union[A, B]` field
  whose nested object has no `@type` (e.g. `BucketRelationship.bucket`,
  `IntentReport.intent`). It kept trying the remaining union members after the first one
  had parsed, passing them the already-built instance; the first member that parses now
  wins. List-valued union fields are unchanged.

### Notes

- `JsonLdExpression.expressionValue` is typed `Any` and passed through as the raw JSON-LD
  value. Its keys are vocabulary terms and `@` keywords that cannot be dataclass fields, so
  the spec's `JsonLdExpressionValue` (and its `context`, `graph` and `common` parts) is not
  modelled, and a JSON-LD `"@type"` inside it is never resolved to an SDK class.
- `Intent.intentSpecification` is typed `IntentSpecificationRef` rather than the schema's
  generic `EntityRef`, as sent by the spec's examples and already used by
  `ProductSpecification` and `ResourceSpecification`.
- `IntentSpecification` follows `ServiceSpecification` and `ResourceSpecification`: the
  schema's `EntitySpecification` parent is flattened in, so `to_dict` emits no
  `@baseType`.
- Not included: `CharacteristicSpecification.@valueSchemaLocation`, which would need a new
  `@`-key mapping in `Entity.to_dict`. `from_dict` still does not read `@schemaLocation`
  back into `_schema_location` (e.g. on `IntentSpecification.targetEntitySchema`).
- Field sets are the union of the base, `_FVO` and `_MVO` schemas; `IntentReport` has no
  variants.

## 0.27.0 — 2026-09-11

Source spec: TMF717 Customer360 v5.0.1.

First coverage of the Customer360 API. Its single REST resource, the read-only
`Customer360` overview, was missing along with the 14 value objects it is made of. Each
value object summarises one of the customer's resources in another API (account,
agreement, appointment, bill, loyalty account, party interaction, payment method,
product order, product, promotion, quote, service problem, trouble ticket) and carries the
`href` of the full resource. The party, contact medium, product order item, time period
and service structures they embed were already present.

### Added

- `Customer360` (CRUD, `customer360/v5/customer360`) — consolidated, read-only overview of
  a customer; its id equals the customer's id. Fields: `id`, `href`, `customer`,
  `account`, `agreement`, `appointment`, `customerBill`, `partyInteraction`,
  `loyaltyAccount`, `paymentMethod`, `productOrder`, `product`, `promotion`, `quote`,
  `serviceProblem`, `troubleTicket`, `validFor`.
- `Customer360CustomerVO` — `id`, `href`, `name`, `status`, `engagedParty`,
  `contactMedium`, `relatedParty`, `validFor`.
- `Customer360AccountVO` — `id`, `href`, `name`, `description`, `accountType`, `state`,
  `lastUpdate`.
- `Customer360LoyaltyAccountVO` — subtype of `Customer360AccountVO`, adds
  `accountBalance`, `relatedParty`, `externalIdentifier`.
- `Customer360AgreementVO` — `id`, `href`, `name`, `agreementType`, `status`,
  `agreementPeriod`, `agreementSpecification`, `engagedParty` (`PartyRef` or
  `PartyRoleRef`).
- `Customer360AppointmentVO` — `id`, `href`, `category`, `description`, `externalId`,
  `creationDate`, `lastUpdate`, `status`, `validFor`, `calendarEvent`.
- `Customer360CustomerBillVO` — `id`, `href`, `billNo`, `category`, `state`.
- `Customer360PartyInteractionVO` — `id`, `href`, `description`, `reason`, `status`,
  `interactionDate`.
- `Customer360PaymentMethodVO` — `id`, `href`, `name`, `description`, `isPreferred`,
  `status`, `statusDate`, `validFor`.
- `Customer360ProductOrderVO` — `id`, `href`, `category`, `description`, `externalId`,
  `priority`, `creationDate`, `completionDate`, `expectedCompletionDate`, `state`,
  `productOrderItem`.
- `Customer360ProductVO` — `id`, `href`, `name`, `description`, `status`,
  `productOffering`.
- `Customer360PromotionVO` — `id`, `href`, `name`, `description`, `type`,
  `lifecycleStatus`, `lastUpdate`, `validFor`.
- `Customer360QuoteVO` — `id`, `href`, `version`, `category`, `description`,
  `creationDate`, `effectiveQuoteCompletionDate`, `expectedFulfillmentStartDate`,
  `expectedQuoteCompletionDate`, `state`, `validFor`.
- `Customer360ServiceProblemVO` — `id`, `href`, `category`, `description`,
  `originatingSystem`, `priority`, `reason`, `status`, `affectedService`.
- `Customer360TroubleTicketVO` — `id`, `href`, `name`, `description`,
  `externalIdentifier`, `priority`, `severity`, `ticketType`, `creationDate`,
  `lastUpdate`, `expectedResolutionDate`, `requestedResolutionDate`, `status`,
  `statusChangeDate`, `statusChangeReason`.
- `AppointmentStateType` enum — `confirmed`, `cancelled`, `pending`, `rescheduled`,
  `inProgress`, `completed`, `expired`, `failed`.
- `TroubleTicketStatusType` enum — `acknowledged`, `rejected`, `pending`, `held`,
  `inProgress`, `cancelled`, `closed`, `resolved`.
- Refs: `AgreementSpecificationRef` (with `description`, `version`), `CalendarEventRef`.

### Changed

- `QuoteStateTypeEnum` (shared by `Quote` and `Customer360QuoteVO`) gains the
  `acknowledged`, `pending` and `declined` members from the spec, and the value of
  `CANCELLED` is corrected from `"canceled"` to the TMF spelling `"cancelled"`. **Breaking
  for `Quote`:** a payload carrying `"canceled"` no longer maps to an enum member and now
  stays a plain string after `from_dict`.
- `ProductOrderItem` gains `itemTerm: Optional[List[OrderTerm]]` and `OrderPrice` gains
  `billingAccount: Optional[BillingAccountRef]`. Both are present in TMF622 v5.0.0 as well
  as in the product order items TMF717 embeds. The pre-existing SDK field
  `ProductOrderItem.orderTerm`, which is not in any TMF spec, is kept unchanged, and
  `CheckProductConfiguration.from_order` still reads item terms from `orderTerm` only.

### Notes

- `Customer360LoyaltyAccountVO` follows the schema and extends `Customer360AccountVO`, so
  `to_dict` emits `@baseType: Customer360AccountVO`; the spec's example shows
  `PartyAccount`.
- Existing enums keep their SDK values where the TMF717 copies differ:
  `ProductOrderStateType` (the spec lists `inProgress.accepted`, the SDK has
  `inProgressAccepted` and `queued`) and `ProductStatusType` (the spec's `"aborted "`
  carries a trailing space).
- Not included, as they are only reachable through the full `Product` embedded in a
  product order item and belong to other APIs: the `AgreementItemRef` and `Intent`
  placeholders, and the v5 fields missing from `GeographicAddress`, `Place` and `Feature`.
- Field sets are the base schemas; TMF717 has no `_FVO` or `_MVO` variants for its
  entities.

## 0.26.0 — 2026-09-09

Source spec: TMF677 Usage Consumption v5.1.0.

First coverage of the Usage Consumption API. Both REST resources of TMF677 were missing:
the `UsageConsumptionReport` that exposes the balances and consumption counters of the
buckets a party consumes, and the `QueryUsageConsumption` task that requests its
calculation. The bucket model the report embeds (owned by TMF654 Prepay Balance
Management) was also absent and is added here as value objects without CRUD. The party,
product, quantity, time-period, characteristic and error structures were already present.

### Added

- `UsageConsumptionReport` (CRUD, `usageConsumption/v5/usageConsumptionReport`) — balances
  and consumption counters calculated at a given point for a device, a subscribed offer or
  option, or a user. Fields: `id`, `href`, `name`, `description`, `creationDate`,
  `lastUpdate`, `validPeriod`, `bucket` (`Bucket` or `BucketRef`), `relatedParty`,
  `partyAccount`, `product`, `logicalResource`.
- `QueryUsageConsumption` (CRUD, `.../queryUsageConsumption`) — task resource extending
  `TaskResource` that requests the calculation of a usage consumption report; the search
  criteria are a partial `UsageConsumptionReport` (`id`, `href`, `state`, `errorMessage`,
  `creationDate`, `searchCriteria`, `usageConsumption`, `relatedParty`, `partyAccount`).
- `Bucket` — a bucket (UsageVolumeProduct in SID) tracking a remaining or consumed quantity
  of usage (`id`, `href`, `name`, `description`, `usageType`, `isShared`, `creationDate`,
  `relatedParty`, `partyAccount`, `product`, `logicalResource`, `bucketSpecification`,
  `bucketRelationship`, `bucketCounter`, `reserveBalance`, `reservedValue`,
  `remainingValue`, `remainingValueName`, `status`, `validFor`).
- `BucketCounter` — a consumption counter (meter) against a bucket (`id`, `href`,
  `consumptionPeriod`, `counterType`, `level`, `user`, `value`, `valueName`,
  `characteristic`).
- `ConsumptionSummary` — subtype of `BucketCounter` with no extra fields, present as a
  distinct wire `@type`.
- `EntityRelationship` — generic v5 relationship base (an `EntityRef` plus `role`,
  `validFor`, `associationSpec`, `relationshipType`), reusable by other specs.
- `BucketRelationship` — `EntityRelationship` subtype linking a bucket to an aggregated or
  aggregating bucket (`bucket` as `Bucket` or `BucketRef`).
- `BucketStatusType` enum — `active`, `suspended`, `expired`.
- Refs: `BucketRef` (with `usageType`), `BucketSpecificationRef`, `BalanceActionRef`,
  `ReserveBalanceRef`, `LogicalResourceRef` (with `value`, e.g. an MSISDN),
  `PartyAccountRef` (subtype of `AccountRef`, adds `status`),
  `UsageConsumptionProductRef` (subtype of `ProductRef`, adds `consumptionSummary`).

### Notes

- `QueryUsageConsumption.state` uses the existing `TaskStateType`, a superset of the values
  TMF677 lists (the SDK enum also carries `accepted`).
- `Bucket`, `BucketCounter` and `ConsumptionSummary` are not REST resources of TMF677 (they
  belong to TMF654), so they carry no `get_resource_path`.
- `Quantity` keeps its existing shape (required `units`/`amount`, `amount` typed `int`);
  TMF677 types `amount` as a float.
- Field sets are the union of each schema's base and `_FVO` variants; TMF677 has no `_MVO`
  variants and its `_FVO` variants add no fields beyond the base.

## 0.25.0 — 2026-09-09

Source spec: TMF656 Service Problem Management v5.0.0.

First coverage of the Service Problem Management API. All six REST resources of TMF656
were missing: the `ServiceProblem` inventory, the read-only `ServiceProblemEventRecord`,
and the four task resources that acknowledge, unacknowledge, group and ungroup problems.
The service, resource, place, party, characteristic, note and error structures they build
on were already present from TMF638, TMF639, TMF673/674 and TMF632/669.

### Added

- `ServiceProblem` (CRUD, `serviceProblemManagement/v5/serviceProblem`) — a problem
  abstracted at the service layer from underlying resource and network events. Fields:
  `id`, `href`, `name`, `description`, `category`, `reason`, `priority`, `status`,
  `statusChangeDate`, `statusChangeReason`, `creationDate`, `lastUpdate`,
  `resolutionDate`, `originatingSystem`, `problemEscalation`, `impactImportanceFactor`,
  `affectedNumberOfServices`, `impactPattern`, `firstAlert`, `responsibleParty`,
  `originatorParty`, `affectedLocation`, `affectedResource`, `affectedService`,
  `rootCauseResource`, `rootCauseService`, `parentProblem`, `underlyingProblem`,
  `underlyingAlarm`, `slaViolation`, `troubleTicket`, `relatedEvent`, `relatedEntity`,
  `relatedParty`, `trackingRecord`, `characteristic`, `externalIdentifier`,
  `errorMessage`, `note`.
- `ServiceProblemEventRecord` (CRUD, `.../serviceProblemEventRecord`) — a read-only
  record of an event related to a service problem, received from another system
  (`id`, `href`, `eventTime`, `eventType`, `recordTime`, `serviceProblem`,
  `notification`).
- `ProblemAcknowledgement` (CRUD, `.../problemAcknowledgement`) — task requesting that
  the problem handler acknowledge a set of problems (`id`, `href`, `state`,
  `trackingRecord`, `problem`, `ackProblem`).
- `ProblemUnacknowledgement` (CRUD, `.../problemUnacknowledgement`) — task rolling
  problems back from acknowledged to submitted (`id`, `href`, `state`, `trackingRecord`,
  `problem`, `unackProblem`).
- `ProblemGroup` (CRUD, `.../problemGroup`) — task grouping problems under a parent
  (`id`, `href`, `state`, `parentProblem`, `childProblem`).
- `ProblemUngroup` (CRUD, `.../problemUngroup`) — task detaching problems from a parent
  (`id`, `href`, `state`, `parentProblem`, `childProblem`).
- `ImpactPattern` — impact of a problem expressed as characteristics rather than through
  the pre-defined attributes (`id`, `href`, `description`, `characteristic`).
- `RelatedEntity` — a reference to an entity of unknown type, qualified by `role`.
- `TrackingRecord` — one modification made to a problem (`id`, `description`, `systemId`,
  `time`, `user`, `characteristic`).
- `StandardIdentifier` — identification of an entity in a standard or regulatory
  definition, e.g. `ISO 3166-1 Alpha 2` / `GB` (`id`, `href`, `format`, `value`).
- `ServiceProblemStateType` enum — `acknowledged`, `rejected`, `pending`, `held`,
  `inProgress`, `resolved`, `cancelled`, `closed`.
- Refs: `ServiceProblemRef`, `EventRef` (with `eventTime`), `ResourceAlarmRef` (with
  `changeRequest`), `SLAViolationRef`, `TroubleTicketRef`.
- `GeographicAddress` gains `geographicAddressType`, `countryCode`
  (`List[StandardIdentifier]`) and `externalIdentifier`, present in the v5 address shape
  TMF656 embeds but absent from the TMF673 v4 spec the class was built from.

### Notes

- The four task resources type `state` as `TaskStateType`. TMF656 declares it a plain
  string, but documents exactly the values (`acknowledged`, `inProgress`,
  `terminatedWithError`, `done`) that the existing enum already carries, and seven other
  task resources in the SDK use it.
- `ServiceProblemEventRecord.notification` is typed `Any`: the spec types it as the
  open `Any` schema, so the payload passes through unconverted.
- Field sets are the union of each schema's base, `_FVO` and `_MVO` variants; for TMF656
  the variants add no fields beyond the base.
- TMF656's embedded copy of `GeographicSite` calls the site-relationship array
  `siteRelationship` and adds a `place` array. Neither appears in the authoritative
  TMF674 v5 spec, whose `geographicSiteRelationship` the SDK already implements, so
  `GeographicSite` is left unchanged.
- The resource path follows the spec's own response examples
  (`https://host:port/tmf-api/serviceProblemManagement/v5/serviceProblem/...`), since the
  `servers` entry is the placeholder `https://serverRoot`.

## 0.24.0 — 2026-09-08

Source spec: TMF683 Party Interaction v5.0.0.

First coverage of the Party Interaction Management API. `PartyInteraction` is the single
REST resource in TMF683, and it is new along with its interaction-item model. The
channel, party, attachment, note and external-identifier structures it builds on were
already present from TMF620, TMF632/669 and TMF652, so no existing class needed changes.

### Added

- `PartyInteraction` (CRUD, `partyInteraction/v5/partyInteraction`) — a past interaction
  between a party and the service provider, capturing where it took place, who started
  it, why, and what it was about. Fields: `id`, `href`, `description`, `direction`,
  `reason`, `status`, `statusChangeDate`, `creationDate`, `lastUpdate`,
  `interactionDate`, `relatedChannel`, `relatedParty`, `attachment`, `note`,
  `interactionItem`, `interactionRelationship`, `externalIdentifier`.
- `InteractionItem` — an item of a party interaction, referring to the entity it is
  about and classified by `interactionItemType` (e.g. Case, Ticket, Incident). Fields:
  `id`, `itemDate`, `reason`, `resolution`, `creationDate`, `lastUpdate`,
  `interactionItemType`, `item`, `relatedChannel`, `relatedParty`, `attachment`, `note`,
  `interactionItemRelationship`.
- `InteractionItemRelationship` — a relationship between two interaction items of the
  same interaction (`id`, `relationshipType`).
- `InteractionRelationship` ref — a relationship from one party interaction to another
  (`_referred_type = "PartyInteraction"`, `relationshipType`).

### Notes

- `PartyInteraction.status` is typed `str`: TMF683 declares it as a plain string. The
  spec's `PartyInteractionStatusExampleType` enum is illustrative only and referenced by
  no schema, so it is not implemented.
- Field set is the union of the `PartyInteraction`, `_FVO` and `_MVO` variants: `_FVO`
  omits `statusChangeDate` and `creationDate`, and `_MVO` also omits `direction`.
- The resource path follows the spec's own response examples
  (`https://host:port/partyInteraction/v5/partyInteraction/...`), since the `servers`
  entry is the placeholder `https://serverRoot`.

## 0.23.0 — 2026-09-06

Source spec: TMF771 Resource Usage Management v5.0.0.

First coverage of the Resource Usage Management API. Both REST resources in TMF771 —
`ResourceUsage` and `ResourceUsageSpecification` — are new, along with their two refs
and the usage-spec relationship. The characteristic, attachment, party and resource
refs they build on were already present from TMF620, TMF632/669 and TMF634/639, so no
existing class needed changes.

### Added

- `ResourceUsage` (CRUD, `resourceUsageManagement/v5/resourceUsage`) — an occurrence of
  usage on a resource, derived from various service usages and described by
  characteristics. Fields: `id`, `href`, `usageDate`, `description`, `usageType`,
  `isBundle`, `usageCharacteristic`, `relatedParty`, `resource`, `usageSpecification`,
  `bundledResourceUsage`, `externalIdentifier`.
- `ResourceUsageSpecification` (CRUD,
  `resourceUsageManagement/v5/resourceUsageSpecification`) — a detailed description of
  a resource usage event that is of interest to the business and can have charges
  applied to it. Fields: `id`, `href`, `name`, `description`, `isBundle`, `lastUpdate`,
  `lifecycleStatus`, `version`, `resourceSpecification`, `specCharacteristic`,
  `attachment`, `bundledResourceUsageSpecification`, `resourceUsageSpecRelationship`,
  `validFor`.
- `ResourceUsageSpecRelationship` — a dependency, substitution or exclusivity
  relationship between resource usage specifications (`id`, `href`, `name`,
  `relationshipType`, `role`, `validFor`).
- `ResourceUsageRef` and `ResourceUsageSpecificationRef` refs.

### Notes

- `ResourceUsageSpecification.lifecycleStatus` is typed `str`: TMF771 declares it as a
  plain string with no enumeration, unlike the TMF767 product usage equivalent.
- `ResourceUsageSpecRelationship` extends `Entity` with inline `id`/`href`/`name`
  rather than `EntityRef`, matching the existing `ResourceSpecificationRelationship`
  and `ServiceSpecRelationship` classes.

## 0.22.0 — 2026-09-04

Source spec: TMF663 Shopping Cart v5.0.0.

First coverage of the Shopping Cart API. `ShoppingCart` is the single REST resource in
TMF663; its supporting cart model (items, prices, terms, relationships) is new, while
the price, party, note and product refs it leans on were already present from TMF620,
TMF632/669 and TMF637.

### Added

- `ShoppingCart` (CRUD, `shoppingCart/v5/shoppingCart`) — the temporary selection and
  reservation of product offerings used in e-commerce, call centre and retail purchase
  flows. Fields: `id`, `href`, `validFor`, `creationDate`, `lastUpdate`,
  `contactMedium`, `cartItem`, `cartTotalPrice`, `relatedParty`.
- `CartItem` — an identified part of a shopping cart, holding the offering or product
  being purchased along with its pricing. Recursive via `cartItem` for bundled
  offerings. Fields: `id`, `action`, `quantity`, `status`, `itemTerm`, `cartItem`,
  `note`, `itemPrice`, `itemTotalPrice`, `product`, `productOffering`,
  `cartItemRelationship`.
- `CartPrice` — an amount representing the price paid for a cart or cart item. Fields:
  `description`, `name`, `priceType`, `productOfferingPrice`, `recurringChargePeriod`,
  `unitOfMeasure`, `price`, `priceAlteration`.
- `CartTerm` — commitment term attached to a cart item (`description`, `name`,
  `duration`).
- `CartItemRelationship` — non-hierarchical relationship between cart items, such as
  `relyOn`, `dependentOn` or `shipping` (`id`, `relationshipType`).
- `CartItemActionType` enum — `add`, `modify`, `delete`, `noChange`.
- `CartItemStatusType` enum — `active`, `saveForLater`; `saveForLater` items are
  excluded from cart totals.

### Notes

- `CartItem.product` is typed `Union[Product, ProductRef]`, the package's existing
  idiom for the spec's `ProductRefOrValue`; no new class was introduced.
- TMF663 types `CartPrice.priceType` and `CartPrice.recurringChargePeriod` as free
  strings. They are annotated here with the shared `PriceType` and
  `RecurringChargePeriod` enums for consistency with every other price class in the
  package; values outside those enums (`"allowance"`, `"week"`, …) are preserved
  as plain strings through `from_dict`/`to_dict`.

## 0.21.0 — 2026-09-04

Source spec: TMF629 Customer Management v5.0.1.

First coverage of the Customer Management API. The whole supporting party-role model
was already present from TMF669; the missing piece was the `Customer` role itself and
its own REST resource.

### Added

- `Customer` (CRUD, `customerManagement/v5/customer`) — the party role played by a
  party that buys products and services from the enterprise. In TMF629 `Customer` is
  defined as `allOf: [PartyRole]` with no additional attributes, so it extends the
  existing `PartyRole` and inherits its full field set (`engagedParty`,
  `partyRoleSpecification`, `account`, `agreement`, `contactMedium`, `paymentMethod`,
  `creditProfile`, `relatedParty`, `characteristic`, `status`, `statusReason`,
  `validFor`). Unlike the other `PartyRole` subtypes it overrides `get_resource_path`,
  because TMF629 exposes `/customer` as a first-class resource (GET, POST, PATCH,
  DELETE) rather than serving it through `partyRoleManagement`.

### Notes

- No new refs, enums or sub-entities were required: every schema in the TMF629
  `Customer` dependency tree (`PartyRef`, `PartyRoleSpecificationRef`, `AccountRef`,
  `AgreementRef`, `PaymentMethodRef`, `Characteristic`, `ContactMedium`,
  `CreditProfile`, `RelatedPartyOrPartyRole`, `TimePeriod`) was already implemented and
  field-complete.
- `PartyRole.role` remains typed as `RoleEnum` rather than the spec's plain `string`;
  the existing SDK typing takes precedence and `Customer` inherits it.

## 0.20.0 — 2026-09-04

Source spec: TMF770 Fraud Management v5.0.0.

First coverage of the Fraud Management API — its single REST resource and the whole
fraud criteria/result model were absent from the SDK.

### Added

- `EvaluateFraudRisk` (CRUD, `fraudManagement/v5/evaluateFraudRisk`) — task resource
  coordinating a fraud evaluation, carrying the target contact mediums under
  assessment, the parties involved, the requested checks and their results. Extends
  the existing `TaskResource`.
- `FraudEvaluationCriteria` / `FraudEvaluationResult` — aggregates of the four
  criteria and four result blocks below.
- `FraudRiskProfileCriteria` / `FraudRiskProfileResult` — SIM, device and line tenure,
  payment method, call forwarding, service status and SIM swap factors; the result
  side expresses tenures as `Duration` and service status as `ServiceStateType`.
- `FraudNetworkAuthenticationCriteria` / `FraudNetworkAuthenticationResult` —
  network-level call verification.
- `FraudScoreCriteria` / `FraudScoreResult` — fraud score with optional explanation.
- `FraudProfileMatchCriteria` / `FraudProfileMatchResult` — profile matching against
  known fraud patterns, with per-element scores in `ProfileMatch`.
- `ProfileMatch` — match element and score for one profile attribute.
- `WebFormContactMedium` — the remaining `ContactMedium` subtype, completing the set
  alongside `EmailContactMedium`, `PhoneContactMedium`, `FaxContactMedium`,
  `SocialContactMedium` and `GeographicAddressContactMedium`.

### Changed

- `ServiceStateType` gained the `created`, `pendingActive` and `pendingTerminate`
  members present in the spec but missing from the enum.

## 0.19.0 — 2026-09-04

Source spec: TMF767 Product Usage Catalog Management v5.0.0.

First coverage of the Product Usage Catalog API — its single REST resource was
entirely absent from the SDK.

### Added

- `ProductUsageSpecification` (CRUD, `productUsageCatalogManagement/v5/productUsageSpecification`) —
  description of a metered product usage, carrying the characteristic specifications
  instantiated on the product usages it describes.
- `ServiceUsageSpecificationRef` — reference to the service usage specification(s)
  involved in producing a product usage specification.
- `TargetProductUsageSchema` — schema/type reference for the target product usage,
  mirroring the existing `TargetProductSchema`.
- `ProductUsageSpecificationLifecycleStatusType` enum
  (`inDesign`, `inTest`, `active`, `obsolete`).

## 0.18.0 — 2026-09-04

Source spec: TMF622 Product Ordering v5.0.0.

Completes the Product Ordering resource surface: the spec exposes two resources
and only `productOrder` was reachable through `BaseCRUDMixin`.

### Added

- `CancelProductOrder` (CRUD, `productOrdering/v5/cancelProductOrder`) — task resource
  requesting cancellation of an existing product order. Mirrors the existing
  `CancelServiceOrder` (TMF641) and `CancelResourceOrder` (TMF652).

## 0.17.0 — 2026-09-04

Source spec: TMF678 Customer Bill Management v5.0.0.

Adds the three Customer Bill resources that were missing; previously only
`AppliedCustomerBillingRate` was implemented, so bills themselves could not be
retrieved through the SDK.

### Added

- `CustomerBill` (CRUD, `customerBill/v5/customerBill`) — the bill/invoice resource.
- `CustomerBillOnDemand` (CRUD, `customerBill/v5/customerBillOnDemand`) — real-time bill creation request.
- `BillCycle` (CRUD, `customerBill/v5/billCycle`) — billing cycle dates.
- `AppliedPayment` — payment applied against a customer bill.
- `BillCycleRef`, `BillCycleSpecificationRef` — new refs. `BillCycleSpecificationRef` is
  distinct from the existing TMF666 `BillingCycleSpecificationRef`; both are needed
  because class names must match the wire `@type`.
- Enums `CustomerBillStateType`, `CustomerBillOnDemandStateType`, `CustomerBillRunType`.

### Changed

- `AppliedCustomerBillingRate` gains `characteristic: Optional[List[Characteristic]]`.
- `AppliedBillingTaxRate` gains `href`.

## 0.16.0 — 2026-09-02

Source spec: TMF666 Account Management v5.0.0.

Completes the Account Management resource surface. Of the seven CRUD resources
the spec defines, only three were reachable through `BaseCRUDMixin`;
`SettlementAccount` was absent entirely and `PartyAccount`, `BillFormat` and
`BillPresentationMedia` existed as value objects with no REST access.

New entities:

- `SettlementAccount` (`PartyAccount`, CRUD) — a party account used for
  settlement purposes. The spec defines it as a pure specialization of
  `PartyAccount` with no additional properties, so it adds only the resource
  path `accountManagement/v5/settlementAccount`.

Fields added to existing entities:

- `BillFormat` — `description`, `id`, `href`
- `BillPresentationMedia` — `description`, `id`, `href`

CRUD support added to existing entities:

- `PartyAccount` → `accountManagement/v5/partyAccount`
- `BillFormat` → `accountManagement/v5/billFormat`
- `BillPresentationMedia` → `accountManagement/v5/billPresentationMedia`

`PartyAccount` gaining `BaseCRUDMixin` leaves the MRO of its existing subclass
`BillingAccount` unchanged in resolution order and does not alter its resource
path.

## 0.15.0 — 2026-09-01

Source spec: TMF674 Geographic Site v5.0.0.

Implements the Geographic Site API. `GeographicSite` existed only as a
`NotImplementedError` placeholder that raised on construction; it is now a real
CRUD dataclass. This makes the third arm of `RelatedPlaceRefOrValue.place`
constructible — the union has referenced the class all along.

New entities:

- `GeographicSite` (`Place`, CRUD) — a managed place such as a retail store,
  warehouse or data centre. Adds `code` (deprecated in the spec),
  `creationDate`, `status`, `siteCategory`, `externalIdentifier`, `note`,
  `capacity`, `relatedParty`, `calendar`, `relatedAddress`, `relatedLocation`,
  `geographicSiteRelationship`, `contactMedium` and `siteFeature` on top of the
  `Place` base. Resource path `geographicSiteManagement/v5/geographicSite`.
- `RelatedGeographicAddressRef` (`Entity`) — `role` plus a `GeographicAddressRef`,
  for addresses used in a named context (`delivery-address`, `office-address`).
- `RelatedGeographicLocationRef` (`Entity`) — `role` plus a
  `GeographicLocationRef` (`retail-complex`, `service-access`).

Fields added to existing classes:

- `GeographicSiteRelationship` — `name`, `associationSpec` (`EntityRef`) and
  `_referred_type`, completing the spec's `EntityRelationship` base.

Notes on deliberate non-changes: the spec places `externalIdentifier` on the
abstract `Place`, but it is declared on `GeographicSite` so the wire shape of
`GeographicAddress` and `GeographicLocation` is untouched. The spec's
`DayOfWeekType` enum is not added — `CalendarPeriod.day` stays `str`.

## 0.14.0 — 2026-09-01

Source spec: TMF673 Geographic Address Management v4.0.0 (`info.version` 4.0.1).

Implements the Geographic Address API. `GeographicAddress` and
`GeographicLocation` existed only as `NotImplementedError` placeholders that
raised on construction; both are now real dataclasses. This also makes two of
the four arms of `RelatedPlaceRefOrValue.place` constructible for the first
time — the union has referenced these classes all along.

New entities:

- `GeographicAddress` (`Place`, CRUD) — the 12 street/locality fields plus
  `geographicLocation` and `geographicSubAddress`. Resource path
  `geographicAddressManagement/v4/geographicAddress`. The API is read-only
  (GET on the collection and on `{id}`); the CRUD mixin is attached for
  consistency with every other resource in the SDK, so `create`/`update`/
  `delete` will be rejected by a conformant server.
- `GeographicAddressValidation` (CRUD) — the task resource the API is named
  for: `submittedGeographicAddress` in, `validGeographicAddress` or
  `alternateGeographicAddress` out, with `state` reusing the existing
  `TaskStateType`. Resource path
  `geographicAddressManagement/v4/geographicAddressValidation`. The spec's
  `_Create` and `_Update` variants are strict subsets of the base schema and
  add no fields, so they are folded into the single class.
- `GeographicLocation` (`Place`) — replaces the stub; adds `bbox`.
- `GeographicLocationRefOrValue` — the ref-or-value form referenced by
  `GeographicAddress.geographicLocation`.
- `GeographicLocationRef` — new `EntityRef`.

Fields added to existing entities:

- `GeographicSubAddress` — `subUnitNumber`, `subUnitType`. TMF673 v4 carries
  these flat on the sub-address, while the v5 shape nests them under
  `subUnit: List[GeographicSubAddressUnit]`; both now deserialize. `subUnit` is
  unchanged.

Not implemented: the GeoJSON layer (`GeoJsonPoint`, `GeoJsonPolygon`,
`GeoJsonLineString`, `GeoJsonMultiPoint`, `GeoJsonMultiLineString` and their
`Point`/`Polygon`/`LineString`/`MultiPoint`/`MultiLineString` payloads). A
payload whose `geographicLocation` carries one of those `@type` values
deserializes to a plain `dict` rather than an entity. Also skipped, per the
SDK's standing convention: `Error`, `EventSubscription`,
`GeographicAddressValidationStateChangeEvent`, and the `Addressable` /
`Extensible` base schemas.

`GeographicSite` remains a placeholder — it belongs to TMF674, not this spec.

## 0.13.0 — 2026-09-01

Source spec: TMF760 Product Configuration v5.0.0.

Completes the API's second REST resource, `QueryProductConfiguration` — the task
that returns the constraints within which a product may be configured (for a new
offering) or the actions that may be applied to it (for a product from
inventory). Its whole sub-entity graph (`ProductConfiguration` and below) was
already present from the `CheckProductConfiguration` side and is reused
unchanged; `ProductConfiguration` needed no fields added, matching the spec 17
for 17.

The spec's `oneOf` pseudo-schemas (`ProductRefOrValue`, `PartyRefOrPartyRoleRef`,
`PartyOrPartyRole`, `PlaceRefOrValue`, `IntentRefOrValue`,
`GeographicLocationRefOrValue`) get no classes of their own — the SDK inlines
them as `Union[...]` at the field, as it already does elsewhere. `Hub`, the eight
`*Event` listeners and the `_EVO`/`_RES` variants are not modelled.

`QueryProductConfigurationItem.state` is typed `Optional[str]`: the spec declares
a plain string with no enumeration (the description offers "accepted, rejected"
only as an example), so unlike the `Check` sibling it gets no enum.

### Added

- `QueryProductConfiguration` (CRUD,
  `productConfiguration/v5/queryProductConfiguration`) — `id`, `href`,
  `instantSync`, `state`, `channel`, `contextEntity`, `contextCharacteristic`,
  `relatedParty`, `requestProductConfigurationItem`,
  `computedProductConfigurationItem`.
- `QueryProductConfigurationItem` — `id`, `state`, `stateReason`, `contextItem`,
  `productConfiguration`, `productConfigurationItemRelationship` and the
  recursive `queryProductConfigurationItem`. Requires `id` at instantiation,
  mirroring `CheckProductConfigurationItem`.
- `CheckProductConfiguration` is now a CRUD resource: it gains `BaseCRUDMixin`
  and `get_resource_path` → `productConfiguration/v5/checkProductConfiguration`.
- `ItemRef.entityId` — present in the spec, previously missing alongside
  `entityHref` and `itemId`.
- `CreditProfile.id` and `CreditProfile.href` — the spec derives it from
  `Addressable`.

### Notes

`GeographicAddress`, `GeographicLocation`, `GeographicSite`, `Intent` and
`AgreementItemRef` remain `NotImplementedError` stubs. TMF760 references them
transitively through `Product`, and its spec carries their full field sets, but
they belong to other APIs and filling them in is left to those.

## 0.12.0 — 2026-09-01

Source spec: TMF936 Open Gateway Operate API — Product Catalog v5.0.0.

Adds the GSMA Open Gateway specializations of the product catalog: the two REST
resources the API exposes (`productOffering`, `productSpecification`) and the
sub-entities and enumerations they narrow. TMF936 layers its types over an
abstract DCS tier (`DcsProductOffering`, `DcsProductSpecification`, …), each
documented as "a subset of the standard schema"; rather than duplicate that
tier, the Open Gateway classes extend the SDK's existing `ProductOffering` /
`ProductSpecification` / `ProductOfferingPrice` / `Attachment` and override only
the fields TMF936 constrains. Consequence: `to_dict()` emits
`@baseType: "ProductOffering"` where a TMF936 server emits
`"DcsProductOffering"`. `Hub`, the four `*Event` schemas and their payloads, the
`_RES` variants and `Error` are not modelled.

This spec has no `_FVO`/`_MVO` variants.

### Added

- `OpenGatewayProductOffering` (CRUD,
  `openGatewayOperateAPIProductCatalog/v5/productOffering`, extends
  `ProductOffering`) — narrows `lifecycleStatus`, `productSpecification`,
  `productOfferingPrice`, `allowedAction` and `attachment`; adds
  `productOfferingTermOrConditionSpecification`.
- `OpenGatewayProductSpecification` (CRUD,
  `openGatewayOperateAPIProductCatalog/v5/productSpecification`, extends
  `ProductSpecification`) — narrows `lifecycleStatus`,
  `productSpecificationRelationship` and `attachment`; adds `allowedAction`,
  which the standard `ProductSpecification` does not carry.
- `UsageVolumeProductSpecification` — discriminator subtype, no added fields.
- `OpenGatewayProductOfferingPrice` (extends `ProductOfferingPrice`) — narrows
  `lifecycleStatus` and `priceType`.
- `OpenGatewayProductOfferingTermOrConditionSpecification` — `id`, `name`,
  `description`, `attachment`.
- `OpenGatewayProductSpecificationRelationship` (extends
  `ProductSpecificationRelationship`) — narrows `relationshipType`.
- `OpenGatewayAttachment` (extends `Attachment`) — narrows `attachmentType`;
  `OpenGatewayFileAttachment` for base64 `content`.
- `ApiVersionInformation` — `apiName`, `apiVersion`, `apiBasePath`,
  `apiGrantInformation`, `apiStatus`.
- `ApiGrantInformation` — `purpose`, `scope`, `grantType`, `legalBasis`.
- `TargetProductOrderItemSchema` — `@schemaLocation` of the target product
  order item schema.

### New refs

- `OpenGatewayProductSpecificationRef` (extends `ProductSpecificationRef`,
  referred type `OpenGatewayProductSpecification`).

### New enums

- `OpenGatewayProductOfferingLifecycleStatusType`,
  `OpenGatewayProductSpecificationLifecycleStatus`,
  `OpenGatewayProductOfferingPriceLifecycleStatus`,
  `OpenGatewayProductOfferingPriceType`,
  `OpenGatewayAllowedProductActionType`, `OpenGatewayAttachmentType`,
  `OpenGatewayProductSpecificationRelationshipType`.
- `ApiStandardNameType`, `ApiStatusType`.
- `DpvPurposeType` (95 values) and `DpvLegalBasisType` (25 values), from the
  W3C Data Privacy Vocabulary v2.

### Changed

- `ApiProductSpecification` now extends `OpenGatewayProductSpecification`
  instead of `ProductSpecification`, and gains `apiStandardName` and
  `apiVersionInformation`. It was previously an empty subclass. The rebase is
  required for `@type` resolution: `from_dict` only switches to a subtype that
  is a subclass of the calling class, so without it
  `OpenGatewayProductSpecification.query_get()` against `/productSpecification`
  would silently drop the API fields. Its resource path changes from
  `productCatalogManagement/v5` to
  `openGatewayOperateAPIProductCatalog/v5/productSpecification`.
- `OpenGatewayURLAttachment` now extends `OpenGatewayAttachment` instead of
  `Attachment`. No fields change — `url` and `mimeType` are still inherited.
- `OpenGatewayAllowedProductAction.action` is narrowed from `ProductActionType`
  to `OpenGatewayAllowedProductActionType` (`add`, `delete`).

## 0.11.0 — 2026-09-01

Source spec: TMF679 Product Offering Qualification v5.0.0.

Adds the geographic place sub-entities the TMF679 payloads reference but the
SDK did not yet model, together with the calendar value objects they use.
None of these are REST resources in the spec, so no `get_resource_path` is
added and the supported-API table is unchanged. Fields are the union across
each schema's base, `_FVO` and `_MVO` variants (identical in all seven cases —
only `required` markers and variant-suffixed types differ); `_EVO` and `_RES`
variants are not modelled.

### New entities

- `HourPeriod` — `startHour`, `endHour`
- `CalendarPeriod` — `day`, `timeZone`, `hourPeriod`, `status`
- `GeographicSubAddressUnit` — `subUnitNumber`, `subUnitType`
- `GeographicSubAddress` — `id`, `href`, `name`, `buildingName`, `levelNumber`,
  `levelType`, `privateStreetName`, `privateStreetNumber`, `subUnit`,
  `subAddressType`
- `GeographicSiteRelationship` — `id`, `href`, `role`, `relationshipType`,
  `validFor`
- `GeographicSiteFeature` (extends `Feature`) — `validFor`, `attachment`,
  `note`, `relatedParty`, `featureCategory`. Note that `validFor` here is a
  **list of `CalendarPeriod`**, not a `TimePeriod`, matching the spec.

### New refs

- `GeographicAddressRelationship` (extends `EntityRef`, referred type
  `GeographicAddress`) — adds `relationshipType`

### Changed

- No existing classes were modified; no fields were added to existing entities.

## 0.10.0 — 2026-08-30

Source spec: TMF676 Payment Management v4.0.0.

The SDK previously covered TMF676 only through `PaymentPlan`. This release adds
the API's two REST resources — `Payment` and `Refund` — plus the sub-entities
they depend on. Paths follow the spec's `basePath` (`payment/v4`), matching the
existing `PaymentPlan` path.

This is a Swagger 2.0 spec, so there are no `_FVO`/`_MVO` variants; the
`_Create` variants add no fields over their base schemas — they only omit
server-assigned ones — so each entity is modelled from the base schema alone.
`*Event` / `*EventPayload`, `EventSubscription` and `Error` schemas are not
modelled.

### Added

- `Payment` (CRUD, `payment/v4/payment`) — settlement of one or more items,
  with payer, channel, account, payment method and per-item amounts.
- `Refund` (CRUD, `payment/v4/refund`) — reimbursement of a previous payment,
  referencing it via `PaymentRef` and carrying the requesting party.
- `PaymentItem` — an individual item settled by a `Payment`.
- `PaymentMethod` — a means of payment; no path in this spec (owned by TMF670),
  so it is a plain entity without CRUD.
- `PaymentMethodRefOrValue` — payment method carried by reference or by value.
- `PaymentStatus` gained the TMF676 transaction states: `pendingAuthorization`,
  `authorized`, `captured`, `failed`, `canceled`, `denied`, `done` (the existing
  `due` / `paid` / `overdue` account values are unchanged). The same value set
  covers the spec's `PaymentStatusExampleType` and `RefundStatusExampleType`.
- `AccountRef` gained `description`, present in the spec's `AccountRef`.

`AccountRef`, `ChannelRef`, `PaymentRef`, `PaymentMethodRef`, `Money`,
`TimePeriod`, `RelatedParty` and `EntityRef` already existed and are reused
as-is. Note that the SDK's `RelatedParty` is v5-shaped (it also carries
`partyOrPartyRole`); all fields TMF676 v4 needs are present.

## 0.9.0 — 2026-08-30

Source spec: TMF641 Service Ordering v4.2.0.

The SDK had no TMF641 coverage at all. This release adds all three of the API's
REST resources plus the sub-entities, references and enums they depend on. Paths
follow the spec's `basePath` (`serviceOrdering/v4`).

This is a Swagger 2.0 spec, so there are no `_FVO`/`_MVO` variants; the
`_Create` / `_Update` variants add no fields over their base schemas — they only
omit server-assigned ones — so each entity is modelled from the base schema
alone, in line with the SDK's single-class-plus-`BaseCRUDMixin` pattern.
`*Event` / `*EventPayload` schemas are not modelled.

`ServiceOrderSpecification` and `ServiceOrderItemSpecification` are each a strict
superset of the spec's `OrderSpecification` / `OrderItemSpecification`, so the
generic bases are implemented as classes in their own right and the service
variants subclass them.

### Added

- `ServiceOrder` — CRUD resource at `serviceOrdering/v4/serviceOrder`: `id`,
  `href`, `category`, `description`, `externalId`, `notificationContact`,
  `priority`, `cancellationDate`, `cancellationReason`, `completionDate`,
  `expectedCompletionDate`, `lastUpdate`, `orderDate`, `requestedCompletionDate`,
  `requestedStartDate`, `startDate`, `state`, `orderSpecification`,
  `errorMessage`, `externalReference`, `jeopardyAlert`, `milestone`, `note`,
  `orderCharacteristic`, `orderRelationship`, `relatedEntity`, `relatedParty`,
  `serviceOrderItem`.
- `CancelServiceOrder` — CRUD resource at `serviceOrdering/v4/cancelServiceOrder`:
  `id`, `href`, `cancellationReason`, `completionMessage`,
  `effectiveCancellationDate`, `requestedCancellationDate`, `state`,
  `errorMessage`, `serviceOrder`.
- `ServiceOrderSpecification` — CRUD resource at
  `serviceOrdering/v4/serviceOrderSpecification`, subclassing `OrderSpecification`
  and adding `serviceOrderItemSpecification`.
- `OrderSpecification` — generic order template: `id`, `href`, `description`,
  `name`, `lastUpdate`, `lifecycleStatus`, `version`, `isAutoResumeAllowed`,
  `isAutoUnlockAllowed`, `isBundle`, `isSyncModeEnabled`, `failurePolicy`,
  `sequencingPolicy`, `targetEntitySchema`, `validFor`, `workflow`, `attachment`,
  `constraint`, `entitySpecRelationship`, `externalIdentifier`, `relatedParty`,
  `specCharacteristic`.
- `OrderItemSpecification` — generic order item template: `id`, `description`,
  `name`, `attachment`, `constraint`, `orderItemSpecRelationship`,
  `specCharacteristic`.
- `ServiceOrderItemSpecification` — subclasses `OrderItemSpecification`, adding
  `actionType`, `otherAction`, `serviceCategory`, `serviceSpecification`.
- `ServiceOrderItem` — `id`, `name`, `otherAction`, `quantity`, `action`, `state`,
  `appointment`, `service`, `errorMessage`, `modifyPath`, `orderItemCharacteristic`,
  `relatedParty`, `serviceOrderItem` (self-nesting), `serviceOrderItemRelationship`.
- `ServiceRefOrValue` — a service carried by reference or by value, mirroring
  `ResourceRefOrValue`.
- `ServiceOrderMilestone` (subclasses `Milestone`), `ServiceOrderJeopardyAlert`
  (subclasses `JeopardyAlert`), `ServiceOrderErrorMessage` and
  `ServiceOrderItemErrorMessage` (both subclass `ErrorMessage`, adding `timestamp`).
- `ServiceOrderRelationship`, `ServiceOrderItemRelationship`,
  `OrderItemSpecRelationship`, `ContextUpdate`, `ExternalReference`.
- `JsonPatch` — `op`, `path`, `value`. RFC 6902's `from` member is not modelled:
  it is a Python keyword and the serializer maps field names to wire names
  verbatim. It applies only to `move` / `copy`, which TMF641 payloads do not use.
- References: `ServiceOrderRef`, `ServiceOrderItemRef`, `EntitySpecificationRef`,
  `ProcessFlowSpecificationRef`.
- Enums: `ServiceOrderStateType`, `ServiceOrderItemStateType`,
  `ServiceOrderItemActionType`, `OrderFailurePolicy`, `OrderSequencingPolicy`.
  `ServiceOrderItemActionType` carries the `other` member that the existing
  `OrderItemActionType` / `ItemActionType` lack.
- `TaskStateType` gains the `accepted` member used by `CancelServiceOrder.state`.
- `Service` gains `operatingStatusContextUpdate`; `ExternalIdentifier` gains
  `href`; `Feature` gains `constraint` (distinct from the existing
  `policyConstraint`).

### Notes

Two spec/SDK divergences are left as they are: `Characteristic.value` and
`CharacteristicValueSpecification.value` stay on the typed subclasses
(`StringCharacteristic`, `IntegerCharacteristic`, …), and
`RelatedEntityRefOrValue` keeps the SDK's `role` + `entity` shape rather than the
spec's flat `id` / `href` / `name`.

## 0.8.0 — 2026-08-28

Source spec: TMF652 Resource Order Management v4.0.0.

The SDK had no TMF652 coverage at all. This release adds both of the API's REST
resources plus the sub-entities and references they depend on. Paths follow the
spec's `basePath` (`resourceOrderingManagement/v4`); no v5 TMF652 spec is vendored.

The `_Create` / `_Update` schema variants add no fields over their base schemas —
they only omit server-assigned ones — so each entity is modelled from the base
schema alone, in line with the SDK's single-class-plus-`BaseCRUDMixin` pattern.

### Added

- `ResourceOrder` — CRUD resource at `resourceOrderingManagement/v4/resourceOrder`:
  `id`, `href`, `category`, `description`, `name`, `externalId`, `orderType`,
  `priority`, `state`, `orderDate`, `completionDate`, `expectedCompletionDate`,
  `requestedCompletionDate`, `requestedStartDate`, `startDate`, `externalReference`,
  `note`, `orderItem`, `relatedParty`.
- `CancelResourceOrder` — CRUD resource at
  `resourceOrderingManagement/v4/cancelResourceOrder`: `id`, `href`,
  `cancellationReason`, `effectiveCancellationDate`, `requestedCancellationDate`,
  `state` (`TaskStateType`), `resourceOrder`.
- `ResourceOrderItem` — `id`, `action` (`OrderItemActionType`), `quantity`, `state`,
  `appointment`, `orderItemRelationship`, `resource`, `resourceSpecification`.
- `ResourceOrderItemRelationship` — `relationshipType`, `orderItem`.
- `ResourceRefOrValue` — a resource carried by reference or by value.
- `AttachmentRefOrValue` — subclasses `Attachment`, adding `isRef` and
  `@referredType`.
- `ExternalId` — `id`, `entityType`, `owner`. Kept distinct from the existing
  `ExternalIdentifier`, which has a different shape (`externalIdentifierType`,
  `value`) and a different `@type` on the wire.
- `ResourceOrderRef`, `ResourceOrderItemRef` — new `EntityRef` subclasses.
- `RelatedPlaceRefOrValue` gained `id`, `href`, `name` and `@referredType`, the flat
  shape TMF652 uses. Existing fields and defaults are unchanged.

### Notes

- `ResourceOrder.state` and `ResourceOrderItem.state` are typed `Optional[str]`:
  TMF652 v4 declares both as free-form strings with no enumeration.
- `CancelOrder` is defined in the spec but referenced nowhere; it is not modelled.
- Event, event-payload and hub schemas are out of scope, as in previous releases.

## 0.7.0 — 2026-08-28

Source spec: TMF633 Service Catalog Management v4.0.0.

All four REST resources of TMF633 were missing from the SDK; this release adds them
together with the sub-entities and references they depend on. Paths follow the spec's
`basePath` (`serviceCatalogManagement/v4`) rather than the v5 used elsewhere, because
no v5 TMF633 spec is vendored.

### Added

- `ServiceCatalog` — CRUD resource at `serviceCatalogManagement/v4/serviceCatalog`:
  `id`, `href`, `name`, `description`, `version`, `lifecycleStatus`, `lastUpdate`,
  `validFor`, `category`, `relatedParty`.
- `ServiceCategory` — CRUD resource at `serviceCatalogManagement/v4/serviceCategory`:
  as above plus `parentId`, `isRoot`, `serviceCandidate`, and nested `category`.
- `ServiceCandidate` — CRUD resource at `serviceCatalogManagement/v4/serviceCandidate`:
  as above plus `serviceSpecification`.
- `ServiceSpecification` — CRUD resource at
  `serviceCatalogManagement/v4/serviceSpecification`: `isBundle`, `targetEntitySchema`,
  `attachment` (typed as the spec's `AttachmentRefOrValue` union,
  `Union[Attachment, AttachmentRef]`), `constraint`, `entitySpecRelationship`,
  `featureSpecification`, `relatedParty`, `resourceSpecification`,
  `serviceLevelSpecification`, `serviceSpecRelationship`, `specCharacteristic`.
- `ServiceSpecRelationship` — `id`, `href`, `name`, `relationshipType`, `role`,
  `validFor`.
- `EntitySpecificationRelationship` — as above plus
  `associationSpec: AssociationSpecificationRef`.
- `TargetEntitySchema` — `_schema_location`, the entity counterpart to the existing
  `TargetResourceSchema`.
- `FeatureSpecificationCharacteristic` — subclass of `CharacteristicSpecification`
  adding `featureSpecCharRelationship` and `featureSpecCharacteristicValue`.
  Subclassing keeps `FeatureSpecification.featureSpecCharacteristic` typed as
  `List[CharacteristicSpecification]` while letting the `@type` discriminator resolve
  payloads to the richer class.
- `FeatureSpecificationCharacteristicRelationship` — `characteristicId`, `featureId`,
  `name`, `relationshipType`, `resourceSpecificationHref`, `resourceSpecificationId`,
  `validFor`.
- New references: `AssociationSpecificationRef`, `ConstraintRef` (with `version`),
  `ServiceCategoryRef` (with `version`), `ServiceLevelSpecificationRef`.
- `version` on the existing `ServiceCandidateRef`, per the spec.
- `constraint: List[ConstraintRef]` on the existing `FeatureSpecification`. The
  pre-existing `policyConstraint: List[PolicyRef]` is unchanged.
- `tests/test_service_catalog.py` covering all four resources.

### Notes

- `ImportJob` and `ExportJob` already match the TMF633 field set, but their
  `get_resource_path` remains bound to `resourceCatalog/v5`, so TMF633's
  `serviceCatalogManagement/v4` job endpoints are not addressable.
- `Quantity.amount` stays `int`; TMF633 types it as `number`.

## 0.6.0 — 2026-08-28

Source spec: TMF632 Party Management v5.0.0.

Both REST resources of TMF632 (`Individual`, `Organization`) were already present and
complete; this release fills in the sub-entities beneath them and replaces the
`NotImplementedError` stubs for the party-role subtypes.

### Added

- `Disability` — `disabilityCode`, `disabilityName`, `validFor`.
- `LanguageAbility` — `languageCode`, `languageName`, `isFavouriteLanguage`, and the
  `writingProficiency` / `readingProficiency` / `speakingProficiency` /
  `listeningProficiency` scores, plus `validFor`.
- `Skill` — `skillCode`, `skillName`, `evaluatedLevel`, `comment`, `validFor`.
- `OtherNameIndividual` — the individual counterpart to the existing
  `OtherNameOrganization`: `title`, `aristocraticTitle`, `generation`, `givenName`,
  `preferredGivenName`, `familyNamePrefix`, `familyName`, `legalName`, `middleName`,
  `fullName`, `formattedName`, `validFor`.
- `IndividualIdentification` — `identificationId`, `identificationType`,
  `issuingAuthority`, `issuingDate`, `validFor`, and `attachment` typed as the spec's
  `AttachmentRefOrValue` union (`Union[Attachment, AttachmentRef]`).
- `CreditProfile` — `creditProfileDate`, `creditRiskRating`, `creditScore`, `validFor`.
  Distinct from the pre-existing `PartyCreditProfile`, which the spec keeps separate.
- `PartyRoleSpecificationRef` — reference to a party role specification.
- Characteristic subtypes: `ObjectCharacteristic` plus the array-valued
  `BooleanArrayCharacteristic`, `IntegerArrayCharacteristic`, `NumberArrayCharacteristic`,
  `ObjectArrayCharacteristic`, and `StringArrayCharacteristic`.
- `tests/test_party.py` covering `Individual`, `Organization`, and the party-role
  subtypes: nested-type sweeps, `@type` round-trips, list validation, and resource paths.

### Changed

- `Consumer`, `Producer`, `BusinessPartner`, and `Supplier` are now real subclasses of
  `PartyRole` instead of stubs raising `NotImplementedError`. This matches the spec, where
  all four derive from `PartyRole` and add no fields of their own. **Breaking for anyone
  relying on their previous bases** — `Consumer` and `Producer` derived from `Party`, and
  `BusinessPartner` and `Supplier` from `Entity`. All four now inherit `PartyRole`'s fields
  and its `partyRoleManagement/v5/partyRole` resource path.
- `Individual`: `disability`, `skill`, `languageAbility`, `individualIdentification`, and
  `otherName` were typed `List[dict]` and are now typed to their proper entity classes, so
  `from_dict` deserializes them instead of leaving raw dicts.
- `PartyRole`: added `agreement` (`List[AgreementRef]`), `creditProfile`
  (`List[CreditProfile]`), and `partyRoleSpecification` (`PartyRoleSpecificationRef`).
- `Characteristic`: added `valueType` on the base class, where the spec declares it. The
  scalar subtypes continue to pin it to their own constant.

## 0.5.0 — 2026-08-28

Source spec: TMF634 Resource Catalog Management v5.0.0.

### Added

- `ResourceCatalog` — the root catalog entity, CRUD-enabled at
  `resourceCatalog/v5/resourceCatalog`. Fields merged from the spec's `Catalog` parent and
  `ResourceCatalog` itself: `id`, `href`, `name`, `description`, `catalogType`, `version`,
  `lifecycleStatus`, `lastUpdate`, `validFor`, `category`, `relatedParty`,
  `externalIdentifier`.
- `ResourceCategory` — CRUD-enabled at `resourceCatalog/v5/resourceCategory`; groups
  candidates and nests via `category` (`parentId`, `isRoot`, `resourceSpecification`,
  `resourceCandidate`, `relatedParty`, `externalIdentifier`, `validFor`).
- `ResourceCandidate` — CRUD-enabled at `resourceCatalog/v5/resourceCandidate`; publishes a
  `ResourceSpecificationRef` into one or more catalogs (`category`, `validFor`,
  `lifecycleStatus`, `externalIdentifier`).
- `ImportJob` and `ExportJob` — batch catalog load/extract tasks, CRUD-enabled at
  `resourceCatalog/v5/importJob` and `resourceCatalog/v5/exportJob` (`contentType`,
  `creationDate`, `completionDate`, `errorLog`, `path`, `url`, `status`; `ExportJob` also
  carries `query`).
- New reference class: `ResourceCategoryRef` (`version`).
- New enum: `JobStateType` (`Not Started`, `Running`, `Succeeded`, `Failed` — the spec
  defines these values in Title Case rather than camelCase).
- Test coverage for all five new resources in `tests/test_resource_catalog.py`.

### Changed

- `ResourceCandidateRef` gains `version`, which the spec defines but the SDK was missing.

### Notes

- `ResourceCandidate.name` is included even though the spec's base schema omits it from
  `properties`: `ResourceCandidate_FVO` lists it under `required` and every example payload
  carries it.
- `lifecycleStatus` is typed `Optional[str]` on all three catalog entities — TMF634 declares
  it as a plain string, unlike TMF620's enumerated equivalent.
- The spec's abstract `Catalog` parent is not implemented as its own class; its fields are
  merged into `ResourceCatalog`, matching how `ProductCatalog` extends `Entity` directly.

## 0.4.0 — 2026-08-28

Source spec: TMF634 Resource Catalog Management v5.0.0.

### Added

- New `ResourceSpecification` subtypes, resolved polymorphically by `@type` and sharing the
  existing `resourceCatalog/v5/resourceSpecification` path:
  - `PhysicalResourceSpecification` (`model`, `part`, `sku`, `vendor`).
  - `ResourceFunctionSpecification`, a `LogicalResourceSpecification` subtype
    (`connectionPointSpecification`, `connectivitySpecification`).
- New entities: `ResourceGraphSpecification` (`id`, `href`, `name`, `description`,
  `graphSpecificationRelationship`, `connectionSpecification`),
  `ResourceGraphSpecificationRelationship` (`relationshipType`, `resourceGraph`) and
  `ConnectionSpecification` (`id`, `href`, `name`, `associationType`, `endpointSpecification`).
- New reference classes: `ConnectionPointSpecificationRef` (`version`),
  `EndpointSpecificationRef` (`role`, `isRoot`, `connectionPointSpecification`),
  `ResourceGraphSpecificationRef`.
- New enums: `ConnectionAssociationType`, `ResourceGraphSpecificationRelationshipType`.
- Resource catalog test coverage in `tests/test_resource_catalog.py`.

### Notes

- No existing classes were modified. `ResourceSpecification` and its whole dependency tree
  (`TargetResourceSchema`, `FeatureSpecification`, `FeatureSpecificationRelationship`,
  `CharacteristicSpecification`, `CharacteristicSpecificationRelationship`,
  `CharacteristicValueSpecification`, `ResourceSpecificationRelationship`, `Attachment`,
  `AttachmentRef`, `RelatedPartyRefOrPartyRoleRef`, `ExternalIdentifier`, `PolicyRef`,
  `IntentSpecificationRef`, `TimePeriod`, `Quantity`) was already field-complete against the
  base, `_FVO` and `_MVO` variants.
- The spec's `CharacteristicSpecification.@valueSchemaLocation` is not implemented: `Entity`
  only maps the reserved `@schemaLocation`, `@referredType`, `@type` and
  `@targetProductOrderItemSchema` keys, and supporting a new one would require changing the
  base class's serialization.

## 0.3.0 — 2026-08-28

Source spec: TMF699 Sales Management v5.0.0.

### Added

- New CRUD resource `SalesOpportunity` (`salesManagement/v5/salesOpportunity`), covering
  `name`, `description`, `creationDate`, `referredDate`, `rating`, `salesOpportunityType`,
  `status`, `statusChangeDate`, `statusChangeReason`, `priority`, `validFor`, `category`,
  `channel`, `marketSegment`, `marketingCampaign`, `salesLead`, `revenueEstimate`, `note`,
  `agreement`, `relatedParty`, `quote`, `salesProject` and `salesOpportunityItem`.
- New entity: `SalesOpportunityItem` (`id`, `action`, `rating`, `priority`,
  `salesOpportunityItemStatus`, `validFor`, `product`, `productOffering`, `revenueEstimate`,
  `salesActivity`, `quoteItem`, `note`, `relatedParty`).
- New reference classes: `SalesActivityRef`, `SalesProjectRef`.
- New enums: `SalesOpportunityStateType`, `SalesOpportunityItemStateType`.
- `SalesOpportunity` test coverage in `tests/test_sales.py`.

### Notes

- The spec's `SalesPriorityType` maps to the existing `SalesLeadPriorityType` enum
  (identical members `low`/`medium`/`high`); no duplicate enum was introduced.
- No existing classes were modified — every entity in `SalesOpportunity`'s dependency tree
  (`RevenueEstimate`, `Note`, `QuoteRef`, `QuoteItemRef`, `RelatedPartyRefOrPartyRoleRef`,
  `CategoryRef`, `ChannelRef`, `MarketSegmentRef`, `MarketingCampaignRef`, `AgreementRef`,
  `ProductRef`, `ProductOfferingRef`, `SalesLeadRef`) was already field-complete.

## 0.2.0 — 2026-08-27

Source spec: TMF699 Sales Management v5.0.0.

### Added

- New reference classes: `MarketingCampaignRef`, `GeographicAddressRef`.
- New entity: `RevenueEstimate` (`amount`, `description`, `revenueType`).
- New `ContactMedium` subtypes: `FaxContactMedium` (`faxNumber`), `SocialContactMedium` (`socialNetworkId`).
- `SalesLead`: new v5 fields `salesLeadType`, `revenueEstimate`, `marketingCampaign`, `marketSegment`, `productOffering`, `agreement`, `prospectContactMedium`, `productSpecification`, `category`, `product` (v4 fields `type`, `estimatedRevenue`, `prospectContact` are kept alongside).
- `GeographicAddressContactMedium`: new `geographicAddress` field.
- Test suite for TMF699 Sales (`tests/test_sales.py`).

### Changed

- `SalesLead.salesOpportunity` is now a list (`Optional[List[SalesOpportunityRef]]`), matching the v5 spec.
- `SalesLead.get_resource_path` now targets `salesManagement/v5/salesLead` (was `v4`).
- `AgreementRef` is now implemented (was a `NotImplementedError` placeholder).

## 0.1.0 — 2026-08-06

### Added

- Initial release: dataclass entity models with `@type` / `@referredType`-aware `from_dict` / `to_dict` serialization, plus a thin `BaseCRUDMixin` REST layer driven by a `Context` object.
- Entity coverage for TMF620 Product Catalog, TMF622 Product Ordering, TMF637 Product Inventory, TMF632 Party Management, TMF669 Party Role, TMF666 Account Management, TMF678 Customer Bill, TMF648 Quote, TMF679 Product Offering Qualification, TMF699 Sales Management (`SalesLead`), TMF723 Policy Management, TMF638 Service Inventory, TMF639 Resource Inventory, TMF634 Resource Catalog, TMF685 Resource Pool, TMF676 Payment, and TMF760 Product Configuration (entity models only) — see the "Supported TM Forum APIs" table in the README.
- Pure-offline test suite exercising serialization, polymorphism, and `__post_init__` validation.
