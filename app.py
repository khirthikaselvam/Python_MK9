import streamlit as st

# Tajuk aplikasi
st.title("Kalkulator BMI Klinik")

# Input pengguna
berat = st.text_input("Masukkan Berat (kg)")
tinggi = st.text_input("Masukkan Tinggi (meter)")

# Butang Kira BMI
if st.button("Kira BMI"):

    try:
        # Tukar input kepada nombor
        berat = float(berat)
        tinggi = float(tinggi)

        # Pengiraan BMI
        bmi = berat / (tinggi * tinggi)

    except ValueError:
        st.error("Sila masukkan nombor yang sah untuk berat dan tinggi.")

    except ZeroDivisionError:
        st.error("Tinggi tidak boleh bernilai 0.")

    except Exception:
        st.error("Ralat tidak dijangka berlaku.")

    else:
        st.success(f"BMI anda ialah: {bmi:.2f}")

    finally:
        st.info("Sistem selesai memproses permintaan anda.")


# Bahagian rekod lama
st.subheader("Rekod Pesakit")

if st.button("Papar Rekod Lama"):

    try:
        with open("rekod_pesakit.txt", "r") as file:
            rekod = file.read()

        st.write(rekod)

    except FileNotFoundError:
        st.warning("Fail rekod belum diwujudkan")