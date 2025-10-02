-- SQLite
WITH CustomerTotals AS (
    SELECT 
        o.CustomerName,
        SUM(p.PaymentAmount) AS TotalSpent
    FROM Orders o
    JOIN Payments p ON o.OrderID = p.OrderID
    GROUP BY o.CustomerName
)
SELECT CustomerName, TotalSpent
FROM CustomerTotals
ORDER BY TotalSpent DESC;
