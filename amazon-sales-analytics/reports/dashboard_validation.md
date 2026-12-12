# Dashboard validation

Expected unfiltered values for each data visual, recomputed with pandas from the table embedded in `dashboard.pbix`. Compare these with what Power BI Desktop shows. This checks field references and numbers, not visual rendering.

## Executive Overview

### Gross order value (USD)

```
Sum(Sheet1.Total Sales): 243,845.00
```

### Completed revenue (filtered to Completed)

```
Sum(Sheet1.Total Sales): 88,530.00
```

### Pending value (filtered to Pending)

```
Sum(Sheet1.Total Sales): 90,285.00
```

### Cancelled value (filtered to Cancelled)

```
Sum(Sheet1.Total Sales): 65,030.00
```

### Total orders

```
CountNonNull(Sheet1.Order ID): 250.00
```

### Avg completed order (filtered to Completed)

```
Avg(Sheet1.Total Sales): 1,006.02
```

### Order value by status

```
           Sum(Sheet1.Total Sales)
Status                            
Cancelled                    65030
Completed                    88530
Pending                      90285
```

### Completed revenue by category (filtered to Completed)

```
                 Sum(Sheet1.Total Sales)
Category                                
Books                                210
Clothing                            1400
Electronics                        55900
Footwear                            1620
Home Appliances                    29400
```

### Completed revenue by city (filtered to Completed)

```
                   Sum(Sheet1.Total Sales)
Customer Location                         
Boston                                7475
Chicago                               7320
Dallas                                7720
Denver                               10370
Houston                              11570
Los Angeles                          11370
Miami                                11680
New York                              5490
San Francisco                         6110
Seattle                               9425
```

### Orders by product and status

```
                           CountNonNull(Sheet1.Order ID)
Product         Status                                  
Book            Cancelled                              7
                Completed                              6
                Pending                               12
Headphones      Cancelled                             10
                Completed                              7
                Pending                                8
Jeans           Cancelled                              9
                Completed                              6
                Pending                                5
Laptop          Cancelled                              5
                Completed                              9
                Pending                               10
Refrigerator    Cancelled                              8
                Completed                              9
                Pending                                7
Running Shoes   Cancelled                              8
                Completed                             10
                Pending                                9
Smartphone      Cancelled                              9
                Completed                             14
                Pending                               12
Smartwatch      Cancelled                              9
                Completed                             14
                Pending                               11
T-Shirt         Cancelled                              4
                Completed                              9
                Pending                                7
Washing Machine Cancelled                              8
                Completed                              4
                Pending                                4
```

## Category & Location

### Break down orders by category and product

```
                                 CountNonNull(Sheet1.Order ID)
Product         Category                                      
Book            Books                                       25
Headphones      Electronics                                 25
Jeans           Clothing                                    20
Laptop          Electronics                                 24
Refrigerator    Home Appliances                             24
Running Shoes   Footwear                                    27
Smartphone      Electronics                                 35
Smartwatch      Electronics                                 34
T-Shirt         Clothing                                    20
Washing Machine Home Appliances                             16
```

### Orders by city

```
                   CountNonNull(Sheet1.Order ID)
Customer Location                               
Boston                                        26
Chicago                                       22
Dallas                                        29
Denver                                        26
Houston                                       32
Los Angeles                                   17
Miami                                         31
New York                                      26
San Francisco                                 19
Seattle                                       22
```

### Status mix by category (share of orders)

```
                           CountNonNull(Sheet1.Order ID)
Category        Status                                  
Books           Cancelled                              7
                Completed                              6
                Pending                               12
Clothing        Cancelled                             13
                Completed                             15
                Pending                               12
Electronics     Cancelled                             33
                Completed                             44
                Pending                               41
Footwear        Cancelled                              8
                Completed                             10
                Pending                                9
Home Appliances Cancelled                             16
                Completed                             13
                Pending                               11
```

## Trends & Fulfilment

### Daily orders (data ends 2 April 2025)

```
60 dates, 250 orders, peak 10 per day
```

### Orders by status

```
           CountNonNull(Sheet1.Order ID)
Status                                  
Cancelled                             77
Completed                             88
Pending                               85
```

### Status mix by payment method

```
                          CountNonNull(Sheet1.Order ID)
Payment Method Status                                  
Amazon Pay     Cancelled                              7
               Completed                             21
               Pending                               13
Credit Card    Cancelled                             16
               Completed                             17
               Pending                               21
Debit Card     Cancelled                             20
               Completed                             14
               Pending                               19
Gift Card      Cancelled                             18
               Completed                              6
               Pending                               18
PayPal         Cancelled                             16
               Completed                             30
               Pending                               14
```

### Orders by payment method

```
                CountNonNull(Sheet1.Order ID)
Payment Method                               
Amazon Pay                                 41
Credit Card                                54
Debit Card                                 53
Gift Card                                  42
PayPal                                     60
```

### By month (April has 2 days only)

```
           Min(Sheet1.Date)  CountNonNull(Sheet1.Order ID)  Sum(Sheet1.Total Sales)
Month Name                                                                         
April            2025-04-01                              6                     3420
February         2025-02-02                            113                   122695
March            2025-03-01                            131                   117730
```

## Product Performance

### Order value by product and status

```
                           Sum(Sheet1.Total Sales)
Product         Status                            
Book            Cancelled                      180
                Completed                      210
                Pending                        645
Headphones      Cancelled                     3200
                Completed                     1400
                Pending                       2700
Jeans           Cancelled                      960
                Completed                      840
                Pending                        680
Laptop          Cancelled                     9600
                Completed                    25600
                Pending                      23200
Refrigerator    Cancelled                    24000
                Completed                    22800
                Pending                      31200
Running Shoes   Cancelled                     1080
                Completed                     1620
                Pending                       1620
Smartphone      Cancelled                     9500
                Completed                    22000
                Pending                      17000
Smartwatch      Cancelled                     4350
                Completed                     6900
                Pending                       4500
T-Shirt         Cancelled                      160
                Completed                      560
                Pending                        340
Washing Machine Cancelled                    12000
                Completed                     6600
                Pending                       8400
```

### Product detail

```
                 Avg(Sheet1.Price)  CountNonNull(Sheet1.Order ID)  Sum(Sheet1.Quantity)  Sum(Sheet1.Total Sales)
Product                                                                                                         
Book                          15.0                             25                    69                     1035
Headphones                   100.0                             25                    73                     7300
Jeans                         40.0                             20                    62                     2480
Laptop                       800.0                             24                    73                    58400
Refrigerator                1200.0                             24                    65                    78000
Running Shoes                 60.0                             27                    72                     4320
Smartphone                   500.0                             35                    97                    48500
Smartwatch                   150.0                             34                   105                    15750
T-Shirt                       20.0                             20                    53                     1060
Washing Machine              600.0                             16                    45                    27000
```
