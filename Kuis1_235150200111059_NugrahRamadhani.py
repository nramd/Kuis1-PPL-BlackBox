class RuangDiskusiSystem:
    """Kelas untuk mengelola status ruang diskusi (State Transition)"""
    def __init__(self):
        self.state = "AVAILABLE"

    def set_state(self, new_state):
        """Fungsi pembantu untuk mengatur state awal sebelum diuji"""
        self.state = new_state

    def handle_event(self, event):
        """Logika transisi berdasarkan Event dan State saat ini"""
        if self.state == "AVAILABLE":
            if event == "BOOK_ROOM":
                self.state = "BOOKED"
                return "VALID: Sistem mencatat peminjaman dan mengubah status."
            return f"INVALID: Event '{event}' ditolak (Ruang belum dipesan)."
        
        elif self.state == "BOOKED":
            if event == "CHECK_IN":
                self.state = "IN_USE"
                return "VALID: Sistem mengizinkan penggunaan."
            elif event == "CANCEL_BOOK":
                self.state = "AVAILABLE"
                return "VALID: Pesanan dibatalkan, ruang dirilis."
            return f"INVALID: Event '{event}' ditolak pada status BOOKED."
        
        elif self.state == "IN_USE":
            if event == "FINISH_USE":
                self.state = "AVAILABLE"
                return "VALID: Sesi selesai, ruang dirilis."
            return f"INVALID: Event '{event}' ditolak (Ruang sedang digunakan)."

def run_transition_test(test_id, sys_obj, initial_state, event, expected_next_state):
    """Fungsi pembantu memformat output State Transition"""
    sys_obj.set_state(initial_state)
    print(f"[{test_id}]")
    print(f"State Awal    : {initial_state}")
    print(f"Trigger Event : {event}")
    
    result_msg = sys_obj.handle_event(event)
    
    print(f"Respons Sistem: {result_msg}")
    
    # Menggabungkan State Akhir dan Status Uji dalam satu baris
    status_uji = "PASS" if sys_obj.state == expected_next_state else "FAIL"
    print(f"State Akhir   : {sys_obj.state} | Status Uji: {status_uji}")
    print("-" * 55)

def validate_duration(duration):
    """Fungsi validasi durasi peminjaman (EP & BVA)"""
    if duration < 1: return "Ditolak (Di bawah batas)"
    if duration > 4: return "Ditolak (Di atas batas)"
    return "Diterima"

def validate_booking(is_terdaftar, no_pelanggaran, ruang_tersedia):
    """Fungsi validasi aturan bisnis (Decision Table)"""
    if not is_terdaftar: return "DITOLAK: TIDAK TERDAFTAR"
    if not no_pelanggaran: return "DITOLAK: ADA PELANGGARAN"
    if not ruang_tersedia: return "DITOLAK: RUANG PENUH"
    return "PEMINJAMAN BERHASIL"

if __name__ == "__main__":
    print("Tester: Nugrah Ramadhani - 235150200111059")
    print("=" * 55)

    # 1. PENGUJIAN EP & BVA
    print("\n[1] PENGUJIAN DURASI PINJAM (EP & BVA)")
    test_cases_durasi = [0, 1, 2, 3, 4, 5]
    for qty in test_cases_durasi:
        print(f"Input Durasi: {qty} jam => Output: {validate_duration(qty)}")

    # 2. PENGUJIAN DECISION TABLE
    print("\n[2] PENGUJIAN ATURAN BISNIS (DECISION TABLE)")
    print(f"(True, True, True)  => {validate_booking(True, True, True)}")
    print(f"(True, True, False) => {validate_booking(True, True, False)}")
    print(f"(True, False, True) => {validate_booking(True, False, True)}")
    print(f"(False, True, True) => {validate_booking(False, True, True)}")

    # 3. PENGUJIAN STATE TRANSITION
    print("\n[3] PENGUJIAN STATE TRANSITION")
    print("=" * 55)
    sys = RuangDiskusiSystem()
    
    print(">>> A. SKENARIO VALID TRANSITION")
    print("-" * 55)
    run_transition_test("TC-STV-01", sys, "AVAILABLE", "BOOK_ROOM", "BOOKED")
    run_transition_test("TC-STV-02", sys, "BOOKED", "CHECK_IN", "IN_USE")
    run_transition_test("TC-STV-03", sys, "BOOKED", "CANCEL_BOOK", "AVAILABLE")
    run_transition_test("TC-STV-04", sys, "IN_USE", "FINISH_USE", "AVAILABLE")
    
    print("\n>>> B. SKENARIO INVALID TRANSITION (NEGATIVE TESTING)")
    print("-" * 55)
    run_transition_test("TC-STI-01", sys, "AVAILABLE", "CHECK_IN", "AVAILABLE")
    run_transition_test("TC-STI-02", sys, "AVAILABLE", "FINISH_USE", "AVAILABLE")
    run_transition_test("TC-STI-03", sys, "BOOKED", "BOOK_ROOM", "BOOKED")
    run_transition_test("TC-STI-04", sys, "IN_USE", "BOOK_ROOM", "IN_USE")