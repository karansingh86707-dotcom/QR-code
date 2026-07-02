import qrcode

# Generate and save a simple QR code
img = qrcode.make("7065770859@ibl")
img.save("python_qr.png")
img.show()    # this line is very important to see the img of qr code