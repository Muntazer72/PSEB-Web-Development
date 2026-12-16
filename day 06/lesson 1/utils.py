def add_tax(amount,rate=0.18):
    return amount * (1 + rate)
def format_pkr(amount):
    return f"RS {amount:,.0f}"


if (__name__ == "__main__"):  # developers uses for his testing purpose
  print(f"For testing the module {tax_reate_amount}")