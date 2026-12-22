SELECT TOP 10 *FROM dbo.Amazon_Sale_Report_Cleaned;

SELECT COUNT(*) AS Total_Records FROM dbo.Amazon_Sale_Report_Cleaned;

SELECT SUM(Amount) AS Total_Sales FROM dbo.Amazon_Sale_Report_Cleaned;

SELECT Status, COUNT(*) AS Total_Orders
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY Status
ORDER BY Total_Orders DESC;

SELECT Category,
       SUM(Amount) AS Total_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY Category
ORDER BY Total_Sales DESC;

SELECT
    Category,
    SUM(Amount) AS Total_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY Category
ORDER BY Total_Sales DESC;

SELECT
    Fulfilment,
    COUNT(*) AS Total_Orders
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY Fulfilment
ORDER BY Total_Orders DESC;

SELECT TOP 10
    [ship-city],
    SUM(Amount) AS Total_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY [ship-city]
ORDER BY Total_Sales DESC;

SELECT
    YEAR([Date]) AS Sales_Year,
    MONTH([Date]) AS Sales_Month,
    SUM(Amount) AS Total_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY YEAR([Date]), MONTH([Date])
ORDER BY Sales_Year, Sales_Month;

SELECT
    Category,
    AVG(Amount) AS Average_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY Category
ORDER BY Average_Sales DESC;

SELECT
    Category,
    COUNT(*) AS Cancelled_Orders
FROM dbo.Amazon_Sale_Report_Cleaned
WHERE Status = 'Cancelled'
GROUP BY Category
ORDER BY Cancelled_Orders DESC;

SELECT
    B2B,
    COUNT(*) AS Total_Orders,
    SUM(Amount) AS Total_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY B2B;

SELECT
    MAX(Amount) AS Highest_Sales,
    MIN(Amount) AS Lowest_Sales
FROM dbo.Amazon_Sale_Report_Cleaned;

SELECT
    [Courier Status],
    COUNT(*) AS Total_Orders
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY [Courier Status]
ORDER BY Total_Orders DESC;

SELECT
    [Sales Channel],
    SUM(Amount) AS Total_Sales,
    COUNT(*) AS Total_Orders
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY [Sales Channel]
ORDER BY Total_Sales DESC;

SELECT
    [ship-state],
    SUM(Amount) AS Total_Sales
FROM dbo.Amazon_Sale_Report_Cleaned
GROUP BY [ship-state]
ORDER BY Total_Sales DESC;