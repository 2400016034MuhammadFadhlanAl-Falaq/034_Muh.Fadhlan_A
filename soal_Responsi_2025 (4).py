# soal_Responsi_2025.py
# Rewritten for compatibility with modern Python versions and improved clarity.

import time
import random

def kumpul_soal():
    """
    Contains the list of all possible questions for the Responsi.
    Returns a list of question strings.
    """
    # The list of questions is simplified to a single list of strings.
    soal_list = [
        'Program konversi bilangan dalam satuan jam, menit, dan detik',
        'Program konversi bilangan dari cm ke km, meter, dan cm',
        'Program konversi bilangan desimal ke heksadesimal, biner, dan oktal',
        'Program untuk menghitung akar persamaan kuadrat dari sebuah bilangan',
        'Program untuk menghitung luas alas, luas permukaan, dan volume sebuah kerucut',
        'Program untuk menampilkan bilangan ganjil mulai dari 1 sampai 100',
        'Program untuk menghitung luas permukaan dan volume sebuah silinder',
        'Program penjumlahan dan perkalian yang hanya menggunakan operator tambah (+)',
        'Program untuk menemukan faktor sebuah bilangan',
        'Program untuk menemukan FPB dari dua buah bilangan',
        'Program kalkulator sederhana',
        'Program Penentuan Harga Buah berdasarkan Kualitas'
    ]
    return soal_list

def soal(nama, nim):
    """
    Starts the Responsi session.
    It selects 3 random questions, prints them, and records the start time.

    Args:
        nama (str): The student's name.
        nim (any): The student's NIM.

    Returns:
        list: A list containing two elements:
              - A list of the 3 selected question strings.
              - The start time (using time.perf_counter()).
    """
    print(f"Nama Mahasiswa : {nama}")
    print(f"NIM mahasiswa  : {nim}")
    print("\nBuatlah flowchart dan kode programnya dari tiga kasus berikut ini:")
    
    # Get all possible questions.
    semua_soal = kumpul_soal()
    
    # Efficiently select 3 unique random questions.
    soal_terpilih = random.sample(semua_soal, 3)
    
    # Print the selected questions.
    for i, s in enumerate(soal_terpilih, 1):
        print(f"{i}. {s}")
    
    # Record the start time using the modern time.perf_counter().
    start_time = time.perf_counter()
    
    print("\nSelamat mengerjakan, waktu dimulai pada:")
    waktu_mulai_terformat = time.asctime(time.localtime(time.time()))
    print(waktu_mulai_terformat)
    
    # Return the selected questions and the start time.
    return [soal_terpilih, start_time]

def selesai(nama, nim, t0):
    """
    Ends the Responsi session.
    It calculates and displays the total time spent.

    Args:
        nama (str): The student's name.
        nim (any): The student's NIM.
        t0 (float): The start time recorded by the soal() function.
    """
    # Record the end time.
    t1 = time.perf_counter()
    
    # Calculate the elapsed time in seconds.
    selisih_waktu = t1 - t0
    
    # Convert elapsed time to a more readable format (minutes and seconds).
    menit = int(selisih_waktu // 60)
    detik = int(selisih_waktu % 60)
    
    print("\n" + "="*40)
    print("RESPONSI SELESAI")
    print("="*40)
    print(f"Nama Mahasiswa : {nama}")
    print(f"NIM mahasiswa  : {nim}")
    
    waktu_selesai_terformat = time.asctime(time.localtime(time.time()))
    print(f"Selesai mengerjakan pada waktu: {waktu_selesai_terformat}")
    print(f"Total waktu pengerjaan: {menit} menit, {detik} detik.")
    print("="*40)