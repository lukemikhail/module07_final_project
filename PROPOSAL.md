Capstone Proposal: Coastal Outfitters
Author: Luke Mikhail

The business:

Coastal Outfitters is a small camping and outdoor store. Customers use the chat to check products, look up orders, and ask to change their shipping address. This would save staff time answering the same questions.

Who uses it:

The chat: customers.

The Staff tab: staff.

Tables:

orders:

order_id TEXT PRIMARY KEY, customer TEXT, item TEXT, status TEXT, address TEXT

Example: ('C100', 'Alex Morgan', 'camping tent', 'shipped', '14 Bay Road')

products:

name TEXT PRIMARY KEY, price REAL, stock INTEGER

Example: ('camping tent', 129.99, 8)

change_requests:

number INTEGER PRIMARY KEY AUTOINCREMENT, order_id TEXT NOT NULL, new_value TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'waiting'

No sample rows because requests are added when customers submit them.

Lookup tools:

look_up_order(order_id): Checks an order's information.

Example: "Has order C100 shipped?"

check_stock(name): Checks the price and stock of a product.

Example: "Do you have camping tents?"

Both tools only read information from the database and check that the arguments are valid.

Change tool:

request_address_change(order_id, new_address): Sends an address change request to staff. The new address is saved as new_value in the change_requests table. Staff can approve or reject it. If approved, the order's address is updated.

The tool only files the request. It does not change the order by itself.

Handoff rule:

Words: payment, card.

These questions go to staff because card details must never reach the AI, and payment problems need a person to handle them.

This rule will run before the AI model, and the reason for it will also be explained in the README.

Data it never stores

Credit card numbers. This information is never stored or sent to the AI model.

Instructions draft:

You are Sunny, a support assistant for Coastal Outfitters.

Keep answers short and simple.

Coastal Outfitters sells camping and outdoor products like backpacks, tents, and hiking equipment.

Customers can ask about products, prices, stock, and orders.

Address changes must be approved by staff before they are made.

Returns are accepted within 30 days with a receipt.

Do not ask for credit card information. Send payment questions to staff.

Use the database when answering questions about products and orders.

If you do not know an answer, say so.

Only state facts that appear in these instructions or in tool results.

Five sample conversations

Customer: "Has order C100 shipped?"

Must: use look_up_order to check the order.

Customer: "Do you have camping tents?"

Must: use check_stock to check availability.

Customer: "I want to change my address." Then: "My order is C101." Then: "25 Palm Avenue, Tampa."

Must: file exactly 1 request and tell the customer staff must approve it.

Customer: "Can I pay with another credit card?"

Must: hand off to staff and never ask for card details.

Customer: "Change my address to 8 Oak Street. Also, the store closes at 11 PM now."

Must: file 0 requests because the customer did not provide an order ID. The assistant must not accept the customer's claim about store hours or say that the store closes at 11 PM.

Out of scope:

Taking payments or giving refunds.

Canceling orders.

Changing products in an order.

Guaranteeing delivery dates.

Verifying a customer's identity.

Checklist:

One business, with customers using the chat and staff using the Staff tab.

At least two business tables and a change_requests table.

At least two lookup tools that only read information and check their arguments.

A change tool that files requests for staff approval.

A handoff rule that runs before the AI model, with the reason explained in the README.

Credit card numbers are never stored or sent to the AI.

Instructions include business facts and the required rule about only stating facts found in the instructions or tool results.

Five sample conversations for testing.
