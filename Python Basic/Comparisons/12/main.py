def check_mount_rental(time_used, time_purchased):
    charge = time_used >= time_purchased
    if charge:
        return "overtime charged"
    return "no charges yet"
    