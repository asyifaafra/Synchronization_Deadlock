import threading
import time

# Membuat kunci untuk masing-masing perangkat keras
lock_scanner = threading.Lock()
lock_printer = threading.Lock()

def proses_copy_dokumen():
    print("▶️ Proses A: Memulai tugas Copy Dokumen.")
    # Proses A mengunci Scanner
    with lock_scanner:
        print("🔒 Proses A: HOLD (Memegang) sumber daya -> Scanner.")
        time.sleep(1) # Jeda untuk memastikan Proses B juga sempat berjalan
        
        print("⏳ Proses A: WAIT (Menunggu) sumber daya -> Printer...")
        # Proses A mencoba mengunci Printer, tapi tertahan karena sedang dikunci Proses B
        with lock_printer:
            print("✅ Proses A: Berhasil menggunakan Scanner dan Printer. Selesai!")

def proses_cetak_dan_arsip():
    print("▶️ Proses B: Memulai tugas Cetak & Arsip.")
    # Proses B mengunci Printer
    with lock_printer:
        print("🔒 Proses B: HOLD (Memegang) sumber daya -> Printer.")
        time.sleep(1) # Jeda untuk memastikan Proses A juga sempat berjalan
        
        print("⏳ Proses B: WAIT (Menunggu) sumber daya -> Scanner...")
        # Proses B mencoba mengunci Scanner, tapi tertahan karena sedang dikunci Proses A
        with lock_scanner:
            print("✅ Proses B: Berhasil menggunakan Printer dan Scanner. Selesai!")

# Menyiapkan 2 thread untuk berjalan bersamaan (paralel)
thread_A = threading.Thread(target=proses_copy_dokumen)
thread_B = threading.Thread(target=proses_cetak_dan_arsip)

# Memulai eksekusi
thread_A.start()
thread_B.start()

thread_A.join()
thread_B.join()

print("🏁 Semua proses berhasil. (Pesan ini TIDAK AKAN MUNCUL karena Deadlock)")