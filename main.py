# --1 vazifa
# SELECT *
# FROM orders
# WHERE ship_country IN ('France', 'Austria', 'Spain');
#
# --2  vazifa
# SELECT *
# FROM orders
# ORDER BY required_date DESC, shipped_date ASC;+
#
# --3  vazifa
# SELECT *
# FROM products
# WHERE quantity_per_unit > '30'
# ORDER BY quantity_per_unit
#
# --4 vazifa
# SELECT *
# FROM products
# WHERE quantity_per_unit > '30'
# ORDER BY quantity_per_unit DESC
# --5 vazifa
# SELECT required_date, order_date
# FROM orders
# WHERE ship_country = 'USA';+-+
# SELECT *
# FROM orders
# WHERE ship_country IN ('France','Austria','USA')
#
# --6 vazifa
# SELECT quantity_per_unit
# FROM products
# WHERE discontinued = 0;