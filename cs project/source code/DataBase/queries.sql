-- Active: 1766076011724@@127.0.0.1@3306@restaurant_db

-- Creating the database
CREATE DATABASE IF NOT EXISTS restaurant_db;

-- Selecting the database
USE restaurant_db;

-- Creating the Menu table
CREATE TABLE menu (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    item_name VARCHAR(50) NOT NULL,
    price DECIMAL(6,2) NOT NULL,
    category VARCHAR(20) NOT NULL
);

-- Creating the Orders table
CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    order_date DATE NOT NULL,
    total_amount DECIMAL(8,2) NOT NULL
);

-- Creating the Order details table
CREATE TABLE order_details (
    detail_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    item_id INT NOT NULL,
    quantity INT NOT NULL,
    item_total DECIMAL(8,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES menu(item_id) ON DELETE CASCADE
);

-- Creating the Sales table
CREATE TABLE sales (
    sales_id INT PRIMARY KEY AUTO_INCREMENT,
    sale_date DATE NOT NULL UNIQUE,
    total_sales DECIMAL(10,2) NOT NULL
);

-- Insert 20 menu items
INSERT INTO menu (item_name, price, category) VALUES
('Paneer Tikka', 180.00, 'Starters'),
('Chicken Tikka', 220.00, 'Starters'),
('Veg Spring Rolls', 140.00, 'Starters'),
('Fish Fingers', 250.00, 'Starters'),
('Paneer Butter Masala', 240.00, 'Main Course'),
('Chicken Curry', 280.00, 'Main Course'),
('Dal Makhani', 180.00, 'Main Course'),
('Palak Paneer', 220.00, 'Main Course'),
('Butter Naan', 40.00, 'Breads'),
('Garlic Naan', 50.00, 'Breads'),
('Tandoori Roti', 30.00, 'Breads'),
('Veg Biryani', 200.00, 'Rice & Biryani'),
('Chicken Biryani', 280.00, 'Rice & Biryani'),
('Jeera Rice', 120.00, 'Rice & Biryani'),
('Gulab Jamun', 80.00, 'Desserts'),
('Rasmalai', 100.00, 'Desserts'),
('Ice Cream', 90.00, 'Desserts'),
('Cold Coffee', 80.00, 'Beverages'),
('Mango Lassi', 70.00, 'Beverages'),
('Masala Chai', 30.00, 'Beverages');

-- Insert 20 orders
INSERT INTO orders (order_date, total_amount) VALUES
('2025-01-01', 535.50),
('2025-01-02', 642.00),
('2025-01-03', 428.00),
('2025-01-04', 749.70),
('2025-01-05', 321.00),
('2025-01-06', 588.30),
('2025-01-07', 456.20),
('2025-01-08', 802.50),
('2025-01-09', 374.50),
('2025-01-10', 695.80),
('2025-01-11', 512.40),
('2025-01-12', 448.90),
('2025-01-13', 623.70),
('2025-01-14', 391.20),
('2025-01-15', 711.60),
('2025-01-16', 489.30),
('2025-01-17', 567.80),
('2025-01-18', 834.20),
('2025-01-19', 422.50),
('2025-01-20', 658.40);

-- Insert 20 order details
INSERT INTO order_details (order_id, item_id, quantity, item_total) VALUES
(1, 5, 2, 480.00),
(1, 9, 1, 40.00),
(2, 13, 2, 560.00),
(2, 18, 1, 80.00),
(3, 1, 2, 360.00),
(3, 19, 1, 70.00),
(4, 6, 2, 560.00),
(4, 10, 3, 150.00),
(5, 7, 1, 180.00),
(5, 11, 3, 90.00),
(6, 12, 2, 400.00),
(6, 15, 2, 160.00),
(7, 8, 1, 220.00),
(7, 14, 2, 240.00),
(8, 13, 2, 560.00),
(8, 16, 2, 200.00),
(9, 3, 2, 280.00),
(9, 20, 2, 60.00),
(10, 5, 2, 480.00),
(10, 17, 2, 180.00);

-- Insert 20 sales records
INSERT INTO sales (sale_date, total_sales) VALUES
('2025-01-01', 535.50),
('2025-01-02', 642.00),
('2025-01-03', 428.00),
('2025-01-04', 749.70),
('2025-01-05', 321.00),
('2025-01-06', 588.30),
('2025-01-07', 456.20),
('2025-01-08', 802.50),
('2025-01-09', 374.50),
('2025-01-10', 695.80),
('2025-01-11', 512.40),
('2025-01-12', 448.90),
('2025-01-13', 623.70),
('2025-01-14', 391.20),
('2025-01-15', 711.60),
('2025-01-16', 489.30),
('2025-01-17', 567.80),
('2025-01-18', 834.20),
('2025-01-19', 422.50),
('2025-01-20', 658.40);

SELECT * FROM menu;
SELECT * FROM orders;
SELECT * FROM order_details;
SELECT * FROM sales; 