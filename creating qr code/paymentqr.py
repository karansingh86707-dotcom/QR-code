import qrcode 
# taking upi id as a input
upi_id=input("Enter yhe UPI : ")

# isse hum url ko define krenge

# upi://pay?pa=UPI_id&pn=Nameofrecepient&am=amount&cu=currency&tn=message

# Defining the payment URL based on Upi_id and the payment app

phonepe_url= f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url= f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
googlepay_url= f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

# Create qr code for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
googlepay_qr = qrcode.make(googlepay_url)




                       # this line is very important to see the img of qr code
phonepe_qr.show()
paytm_qr.show()
googlepay_qr.show()