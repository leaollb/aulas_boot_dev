def should_serve_customer(customer_age, on_break, time):
    can_serve = (customer_age >= 21) and (on_break == False) and (time >= 5 and time <= 10)
    return can_serve
