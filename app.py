import streamlit as st
import re
import string

st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")
st.title("🔐 Pengecek Kekuatan Kata Sandi")
st.write("Cek seberapa kuat password kamu secara real-time!")

password = st.text_input("Masukkan Password Kamu:", type="password")

def check_strength(pw):
    score = 0
    feedback = []

    if len(pw) >= 8:
        score += 1
    else:
        feedback.append("Minimal 8 karakter")
    
    if len(pw) >= 12:
        score += 1
    
    if re.search(r"[A-Z]", pw):
        score += 1
    else:
        feedback.append("Tambahkan huruf besar (A-Z)")
    
    if re.search(r"[a-z]", pw):
        score += 1
    else:
        feedback.append("Tambahkan huruf kecil (a-z)")
    
    if re.search(r"[0-9]", pw):
        score += 1
    else:
        feedback.append("Tambahkan angka (0-9)")
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", pw):
        score += 1
    else:
        feedback.append("Tambahkan simbol (!@#$%)")

    return score, feedback

if password:
    score, feedback = check_strength(password)
    
    # Progress Bar
    st.progress(score / 6)
    
    if score <= 2:
        st.error(f"Kekuatan: LEMAH ({score}/6) 😟")
        st.write("Password kamu mudah ditebak!")
    elif score <= 4:
        st.warning(f"Kekuatan: SEDANG ({score}/6) 😐")
        st.write("Sudah lumayan, tapi masih bisa ditingkatkan.")
    elif score == 5:
        st.info(f"Kekuatan: KUAT ({score}/6) 🙂")
        st.write("Bagus! Hampir sempurna.")
    else:
        st.success(f"Kekuatan: SANGAT KUAT ({score}/6) 🎉")
        st.write("Password kamu sangat aman!")
    
    if feedback:
        st.subheader("Saran Perbaikan:")
        for f in feedback:
            st.write(f"- {f}")

    # Estimasi waktu retak
    st.subheader("Info Tambahan")
    st.write(f"Panjang password: {len(password)} karakter")
    st.write(f"Jumlah karakter unik: {len(set(password))}")

st.markdown("---")
st.caption("Dibuat oleh Anne | Untuk Tugas Aplikasi Python")