-- Revenue by State + Product
SELECT State, Product, SUM(Quantity * Price) AS TotalRevenue
FROM Orders
GROUP BY State, Product

UNION ALL

-- Subtotal by State
SELECT State, 'ALL Products' AS Product, SUM(Quantity * Price) AS TotalRevenue
FROM Orders
GROUP BY State

UNION ALL

-- Subtotal by Product
SELECT 'ALL States' AS State, Product, SUM(Quantity * Price) AS TotalRevenue
FROM Orders
GROUP BY Product

UNION ALL

-- Grand Total
SELECT 'ALL States' AS State, 'ALL Products' AS Product, SUM(Quantity * Price) AS TotalRevenue
FROM Orders;
