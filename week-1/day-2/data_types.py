# str - Strings

company = "Aeroflex"
symbol = "AEROFLEX"
exchange = "NSE"
trade_side = "BUY"

print(company)
print(symbol)
print(exchange)
print(trade_side)

# int — Integers

quantity = 500
trading_volume = 10000
number_of_trades = 250

print(quantity)
print(trading_volume)
print(number_of_trades)

# Exercise - int
morning_trade_volume_shares = 15000
afternoon_trade_volume_shares = 25000
total_trading_volume = morning_trade_volume_shares + afternoon_trade_volume_shares
print(total_trading_volume)

# float - Float
temperature = 32.5
print(temperature)

opening_price = 245.50
closing_price = 248.75
price_difference = closing_price - opening_price
print(price_difference)

# Exercise 1 - float
opening_price = 245.50
closing_price = 252.75
highest_price = 255.80
lowest_price = 243.25

price_diff_closing_opening = closing_price - opening_price

print(opening_price)
print(closing_price)
print(highest_price)
print(lowest_price)
print(price_diff_closing_opening)


# Exercise 2 - float
previous_closing_price = 250.50
current_closing_price = 258.75

abs_price_difference = current_closing_price - previous_closing_price
percentage_price_change = ((current_closing_price - previous_closing_price)/previous_closing_price)*100

print(abs_price_difference)
print(percentage_price_change)


# Boolean (bool)
is_active = True
is_completed = False

print(is_active)
print(is_completed)


is_verified = True
is_buy_trade = False

print(is_verified)
print(is_buy_trade)


# Exercise 1 - Boolean
is_market_open = True
is_data_verified = True
is_trade_buy = False
is_trade_settled = False

print(is_market_open)
print(is_data_verified)
print(is_trade_buy)
print(is_trade_settled)

# Exercise 2 - Boolean
is_market_open_for_A = True
is_data_verified_for_A = True
is_market_open_for_B = False
is_data_verified_for_B = True
is_market_open_for_C = True
is_data_verified_for_C = False

print(is_market_open_for_A)
print(is_data_verified_for_A)
print(is_market_open_for_B)
print(is_data_verified_for_B)
print(is_market_open_for_C)
print(is_data_verified_for_C)


# Identifying data types using type()
name = "Rahul"
age = 30
salary = 45000.50
is_employed = True

print(type(name))
print(type(age))
print(type(salary))
print(type(is_employed))

# exercise — identify market-data types
print(type(company))
print(type(quantity))
print(type(opening_price))
print(type(is_data_verified))

# exercise — market-data profiling
instrument_symbol = "INFY"
exchange = "NSE"
traded_volume = 250000
closing_price = 1525.75
is_verified = True

print(type(instrument_symbol))
print(type(exchange))
print(type(traded_volume))
print(type(closing_price))
print(type(is_verified))


# Explicit type conversion
price = "1525.75"

# print(price + 10)   # produces error

converted_price = float(price)
print(converted_price)
print(type(converted_price))

# Exercise - Explicit type conversion
market_price = "2485.65"
converted_market_price = float(market_price)
print(market_price)
print(type(market_price))
print(converted_market_price)
print(type(converted_market_price))

# int - conversion
quantity = "500"

converted_quantity = int(quantity)

print(converted_quantity)
print(type(converted_quantity))

# Exercise - int conversion
morning_volume = "15000"
afternoon_volume = "25000"
converted_morning_volume = int(morning_volume)
converted_afternoon_volume = int(afternoon_volume)

total_volume = converted_morning_volume + converted_afternoon_volume

print(morning_volume)
print(type(morning_volume))
print(afternoon_volume)
print(type(afternoon_volume))
print(converted_morning_volume)
print(type(converted_morning_volume))
print(converted_afternoon_volume)
print(type(converted_afternoon_volume))
print(total_volume)
print(type(total_volume))


# str - conversion
price = 250
price_text = str(price)

print(price_text)
print(type(price_text))


closing_price = 1525.75

price_text = str(closing_price)

print("Closing price: " + price_text)

# Exercise - str conversion
instrument_symbol = "INFY"
closing_price = 1525.75
print(type(closing_price))
trading_volume = 250000
print(type(trading_volume))

closing_price_text = str(closing_price)
print(closing_price_text)
print(type(closing_price_text))

trading_volume_text = str(trading_volume)
print(trading_volume_text)
print(type(trading_volume_text))

# Exercise — string concatenation
print(instrument_symbol + " closing price is " + closing_price_text + " and trading volume is " + trading_volume_text)

# Implicit vs Explicit Type Conversion
# A. Implicit Conversion
quantity = 100
price = 245.50

result = quantity + price

print(result)
print(type(result))

# B. Explicit Conversion
market_price = "1525.75"

converted_price = float(market_price)

print(type(market_price))
print(type(converted_price))

# Exercise - Implicit vs Explicit Type Conversion
price_one = "245.75"
price_two = "245.75INR"
volume_one = "15000"
volume_two = "15K"

print(float(volume_one))
# print(int(price_one)) - produces ValueError


# exercise — correct invalid conversions
closing_price = "245.75"
trading_volume = "15000"
price_with_currency = "300.50INR"
volume_with_suffix = "25K"

# 1. Convert closing_price into a float.
converted_closing_price = float(closing_price)
# 2. Convert trading_volume into an integer.
converted_trading_volume = int(trading_volume)
# 3. Explain why price_with_currency cannot directly be converted into a float.
# -- Because it contains alphabet characters and is not a pure numerical value.
# 4. Explain why volume_with_suffix cannot directly be converted into an integer.
# -- Because it contains alphabet characters and is not a pure numerical value.
# 5. Print the successfully converted values and inspect their types.
print(converted_closing_price)
print(type(converted_closing_price))
print(converted_trading_volume)
print(type(converted_trading_volume))

# challenge — mixed market data
instrument = "RELIANCE"
exchange = "NSE"
quantity = "1200"
opening_price = "1250.75"
is_verified = True

# 1. Print the data type of all five variables.
print(type(instrument))
print(type(exchange))
print(type(quantity))
print(type(opening_price))
print(type(is_verified))
# 2. Convert quantity into an integer.
converted_quantity = int(quantity)
# 3. Convert opening_price into a float.
converted_opening_price = float(opening_price)
# 4. Calculate the total trade value using converted quantity × converted opening price.
total_trade_value = converted_quantity * converted_opening_price
# 5. Convert the calculated trade value into a string.
total_trade_value_text = str(total_trade_value)
# 6. print this message: RELIANCE trade value is 1500900.0
print(instrument + " trade value is " + total_trade_value_text)