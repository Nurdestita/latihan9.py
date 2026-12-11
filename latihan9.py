saldo = 8000000

def tarik_tunai(pin, nominal):
    result = "gagal"
    global saldo
    # saldo = 10000000
    if pin==412261:
        saldo = saldo-nominal
        print("anda berhasil tarik uang {}".format(nominal))
        print("sisa saldo {}".format(saldo))
        result = "sukses"
    else:
        print("pin anda salah") 

    return result

def transfer_uang(pin, norek, nominal):
  proses_tarik = tarik_tunai(pin, nominal)
  if proses_tarik == "sukses":
    print("transfer ke rekening {} sebesar {} berhasil".format(norek, nominal))
  return proses_tarik


hasil = transfer_uang(412261, "12345678", 3000000)
print(hasil)
