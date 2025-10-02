-- SQLite
SELECT 
    OrderID,
    CustomerName,
    STRFTIME('%Y', OrderDate) AS OrderYear,
    STRFTIME('%m', OrderDate) AS OrderMonth
FROM Orders;
