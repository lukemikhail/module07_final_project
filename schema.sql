
CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer TEXT NOT NULL,
    item TEXT NOT NULL,
    status TEXT NOT NULL,
    address TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    name TEXT PRIMARY KEY,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    number INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT NOT NULL,
    new_value TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO orders (order_id, customer, item, status, address)
VALUES
    ('C100', 'Alex Morgan', 'camping tent', 'shipped', '14 Bay Road'),
    ('C101', 'Jamie Lee', 'hiking backpack', 'processing', '25 Palm Avenue'),
    ('C102', 'Chris Taylor', 'sleeping bag', 'delivered', '8 Oak Street'),
    ('C103', 'Morgan Reed', 'camping stove', 'processing', '42 Beach Road'),
    ('C104', 'Taylor Brooks', 'hiking boots', 'shipped', '19 Pine Street');

INSERT OR IGNORE INTO products (name, price, stock)
VALUES
    ('camping tent', 129.99, 8),
    ('hiking backpack', 79.99, 12),
    ('sleeping bag', 49.99, 15),
    ('camping stove', 59.99, 6),
    ('hiking boots', 89.99, 0);

