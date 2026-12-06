# Startup Project — Farm-to-Home Marketplace

**Working idea:** connect local farmers directly with households so consumers can buy fresh farm products with transparent sourcing and fewer intermediaries.

## Product vision

Build an end-to-end marketplace that helps farmers publish available produce and helps consumers discover, order, and receive it at home or at a convenient pickup point. The platform coordinates the transaction and fulfillment; it should make the farmer, product origin, price, availability, and delivery expectations clear to both sides.

This is a product concept, not a claim that the platform can eliminate every intermediary. Payments, transport, packaging, and local regulations may involve partners and need to be validated for the launch region.

## Users and needs

- **Farmers:** create a profile, verify contact and farm details, list products and available quantities, set prices and order cutoffs, manage orders, and see settlement status.
- **Consumers:** browse by product and location, understand origin and freshness, compare price and delivery options, place and track orders, and request help with an issue.
- **Operations/admin:** review farmer applications and listings, monitor orders and fulfillment, resolve disputes, manage refunds, and view marketplace health.
- **Delivery or pickup partners:** receive assigned fulfillment tasks and update pickup, handoff, and delivery status where delivery is supported.

## End-to-end customer and farmer journey

1. Farmer signs up, submits farm and contact information, and is approved before selling.
2. Farmer adds products, photos, unit and price, available quantity, harvest/availability date, and order cutoff.
3. Consumer enters a delivery area or selects a pickup point, then browses products available for that location and date.
4. Consumer adds items to a cart, sees item totals, fees, delivery/pickup timing, and the final amount before confirming.
5. The platform reserves inventory and creates an order. Payment is handled through a sandbox provider during the prototype; production payment and payout choices depend on the launch market.
6. Farmer accepts or rejects the order and prepares the produce. Inventory is adjusted to prevent overselling.
7. A delivery partner or pickup workflow records handoffs and status updates; the consumer can track the order and receive notifications.
8. The consumer confirms receipt or reports a missing, damaged, or incorrect item. Support can resolve the issue with a replacement, credit, or refund workflow.
9. The farmer sees completed orders, fees, and payout status, with a record of each order and settlement.
10. Operations reviews cancellations, fulfillment times, complaints, refunds, and repeat purchasing to improve the service.

## MVP boundaries

Start with one launch area, a small group of onboarded farmers, a focused product catalog, and one fulfillment model (scheduled delivery **or** pickup). Validate the marketplace manually before automating every operational edge case.

The first usable version should include:

- Farmer registration and admin approval.
- Product listings with availability, units, pricing, origin, and order cutoff.
- Location-aware catalog and a consumer cart/checkout flow.
- Order and inventory state tracking with cancellation rules.
- Sandbox payment flow and a documented fee/payout calculation; no real-money processing in the learning prototype.
- Basic delivery or pickup status updates and consumer notifications.
- Admin views for farmer/listing approval, order monitoring, and issue resolution.
- A small dashboard for orders, fulfillment, cancellations, refunds, and repeat customers.

## Core system flow

```text
Farmer portal -> farmer and product onboarding -> approved catalog / availability
Consumer app -> location and catalog -> cart / checkout -> order service
Order service -> inventory reservation -> sandbox payment -> farmer order queue
Fulfillment -> delivery or pickup updates -> consumer tracking and notifications
Support / admin -> cancellations, refunds, disputes, farmer approvals, reporting
```

## Build sequence

1. **Validate the problem:** interview farmers and consumers in one candidate region; document current selling channels, pain points, willingness to pay, seasonality, and delivery constraints.
2. **Choose the operating model:** define launch geography, delivery versus pickup, who sets prices, who packs products, order cutoff, substitutions, cancellations, refunds, and marketplace fees.
3. **Map workflows and contracts:** define user roles, product and inventory rules, order state transitions, payment/payout states, notifications, and admin actions.
4. **Prototype the experience:** design farmer onboarding/listing, consumer browse/cart/checkout, order tracking, and the operations console; test the flows before building integrations.
5. **Build a vertical slice:** use synthetic accounts and a small seeded catalog to complete one order from listing through fulfillment and simulated settlement.
6. **Harden marketplace behavior:** test overselling, stale availability, partial fulfillment, failed payment, cancellation, refund, duplicate notifications, and delivery exceptions.
7. **Pilot and measure:** run a small, consent-based pilot only after validating local food, business, tax, consumer-protection, privacy, payment, and delivery requirements with qualified local sources.

## Important product decisions to validate

- Which city/region and product categories are in the first pilot?
- Is fulfillment scheduled home delivery, pickup, or both, and who is responsible for transport and packaging?
- Are prices set by farmers, the platform, or jointly? What fees fund operations?
- How are seasonal availability, minimum order quantities, substitutions, and unsold produce handled?
- What identity, farm, and product information should be verified and shown to consumers?
- Which payment methods and farmer payout schedule fit the launch market?
- What local rules apply to selling, labeling, transporting, and refunding fresh food?

## Definition of done for the prototype

- A seeded farmer can be approved, publish available products, and receive an order.
- A consumer can find products for a service area, place a simulated order, and follow its status.
- Inventory cannot be oversold in concurrent or repeated checkout attempts.
- Cancellation, partial fulfillment, issue reporting, and simulated refund/payout states are demonstrable.
- Admin users can review onboarding and resolve an order issue.
- Tests cover permissions, pricing totals, inventory reservation, state transitions, and failure paths.
- Documentation clearly identifies assumptions, pilot decisions still open, and what must be checked before processing real payments or launching publicly.

## Suggested project structure

```text
src/
  farmers/
  catalog/
  orders/
  payments/
  fulfillment/
  support/
  admin/
tests/
data/synthetic/
docs/
README.md
```

Use the root `.venv` and root `requirements.txt` for any Python work in this repository. Do not add a nested virtual environment or independent dependency manifest.

## Run the portal

From the repository root in PowerShell:

```powershell
Push-Location projects/04-startup-work-farm-to-home-marketplace
../../.venv/Scripts/python.exe -m uvicorn app:app --reload
```

Open `http://127.0.0.1:8000` for the portal and `http://127.0.0.1:8000/docs` for the API explorer. On first run, the app seeds a local sample catalog in `data/farm_to_home.sqlite3`; orders and listings persist there. Python dependencies come from the repository root environment.

## Prototype capabilities

- **Shop the harvest:** search and filter the sample catalog, adjust a one-farm basket, choose delivery or pickup, and place a simulated order. Place separate orders for different farms so each farm can manage its own fulfillment.
- **Farm desk:** select an approved sample farm, publish a listing, view its orders, and advance fulfillment from acceptance to handoff.
- **Operations:** review farmer applications, approve a farm, monitor order/payment states, and cancel eligible orders with simulated refunds and inventory restoration.
- **API:** FastAPI and SQLite persist farmers, products, order snapshots, inventory, and order status. Checkout uses a write transaction to reserve stock.

This is a local learning prototype, not a production marketplace. It has no authentication or authorization, real payment processing, live delivery integration, or validated local food/business compliance. The sample catalog and INR prices are illustrative. Do not enter sensitive personal or financial information.

Run the focused API tests from the repository root:

```powershell
.venv/Scripts/python.exe -m pytest projects/04-startup-work-farm-to-home-marketplace/tests -q
```
