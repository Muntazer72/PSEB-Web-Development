# generate a bill there are 3 main factors 1st is units which are enter by the customers
# 2nd is a general sales tax which is fix 10% for 100 units and 15% for 101 to 200 units and 20% for 201 to 400 units and 25% for more then 400 units
# also 3rd is rate 

# Get units from customer
units = int(input("Enter units used: "))

# Determine rate and GST percentage based on units
if units <= 100:
    rate = 10
    gst_rate = 0.10
elif units <= 200:
    rate = 15
    gst_rate = 0.15
elif units <= 400:
    rate = 20
    gst_rate = 0.20
else:
    rate = 25
    gst_rate = 0.25

# Calculate base bill, GST, and final total
base_bill = units * rate
gst = base_bill * gst_rate
total_bill = base_bill + gst

print(f"Base Bill: Rs {base_bill}")
print(f"GST: Rs {gst}")
print(f"Total Bill: Rs {total_bill}")