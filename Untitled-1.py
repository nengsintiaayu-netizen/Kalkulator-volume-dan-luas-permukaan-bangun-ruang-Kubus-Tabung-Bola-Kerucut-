import math

print("======================================")
print(" KALKULATOR VOLUME DAN LUAS PERMUKAAN")
print("======================================")
print("1. Kubus")
print("2. Tabung")
print("3. Bola")
print("4. Kerucut")

pilihan = int(input("\nPilih bangun ruang (1-4): "))

if pilihan == 1:
    print("\n--- KUBUS ---")
    s = float(input("Masukkan panjang sisi: "))

    volume = s ** 3
    luas = 6 * s ** 2

    print("Volume kubus =", volume)
    print("Luas permukaan kubus =", luas)

elif pilihan == 2:
    print("\n--- TABUNG ---")
    r = float(input("Masukkan jari-jari: "))
    t = float(input("Masukkan tinggi: "))

    volume = math.pi * r ** 2 * t
    luas = 2 * math.pi * r * (r + t)

    print("Volume tabung =", volume)
    print("Luas permukaan tabung =", luas)

elif pilihan == 3:
    print("\n--- BOLA ---")
    r = float(input("Masukkan jari-jari: "))

    volume = (4/3) * math.pi * r ** 3
    luas = 4 * math.pi * r ** 2

    print("Volume bola =", volume)
    print("Luas permukaan bola =", luas)

elif pilihan == 4:
    print("\n--- KERUCUT ---")
    r = float(input("Masukkan jari-jari: "))
    t = float(input("Masukkan tinggi: "))

    s = math.sqrt(r ** 2 + t ** 2)

    volume = (1/3) * math.pi * r ** 2 * t
    luas = math.pi * r * (r + s)

    print("Volume kerucut =", volume)
    print("Luas permukaan kerucut =", luas)

else:
    print("Pilihan tidak tersedia!")

print("\n======================================")
print("       PERHITUNGAN SELESAI")
print("======================================")
