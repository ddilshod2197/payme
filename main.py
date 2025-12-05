s = input("Summa: ")
t = input("Telefon (+998): ").replace(" ","")
print(f"\nPayme → https://payme.uz/{t};{int(s)*100}")
print(f"Click → https://my.click.uz/services/pay?service_id=19345&merchant_id=12494&amount={s}&phone_number={t}")
