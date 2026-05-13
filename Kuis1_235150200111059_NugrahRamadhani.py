class RuangDiskusiSystem:
    """Kelas untuk mengelola status ruang diskusi (State Transition)"""
    def __init__(self):
        self.state = "AVAILABLE"

    def set_state(self, new_state):
        self.state = new_state

    def handle_event(self, event):
        """Logika transisi mengembalikan tuple (status_berhasil, pesan)"""
        if self.state == "AVAILABLE":
            if event == "BOOK_ROOM":
                self.state = "BOOKED"
                return True, f"State sekarang: {self.state}"
            return False, f"Transisi {event} ditolak pada state {self.state}"
        
        elif self.state == "BOOKED":
            if event == "CHECK_IN":
                self.state = "IN_USE"
                return True, f"State sekarang: {self.state}"
            elif event == "CANCEL_BOOK":
                self.state = "AVAILABLE"
                return True, f"State sekarang: {self.state}"
            return False, f"Transisi {event} ditolak pada state {self.state}"
        
        elif self.state == "IN_USE":
            if event == "FINISH_USE":
                self.state = "AVAILABLE"
                return True, f"State sekarang: {self.state}"
            return False, f"Transisi {event} ditolak pada state {self.state}"

def validate_duration(duration):
    if duration < 1: return "Ditolak (Di bawah batas)"
    if duration > 4: return "Ditolak (Di atas batas)"
    return "Diterima"

def validate_booking(is_terdaftar, no_pelanggaran, ruang_tersedia):
    if not is_terdaftar: return "DITOLAK: TIDAK TERDAFTAR"
    if not no_pelanggaran: return "DITOLAK: ADA PELANGGARAN"
    if not ruang_tersedia: return "DITOLAK: RUANG PENUH"
    return "PEMINJAMAN BERHASIL"

if __name__ == "__main__":
    print("Tester: Nugrah Ramadhani - 235150200111059")
    print("=" * 60)

    # 1. PENGUJIAN EP & BVA
    print("\n[1] PENGUJIAN DURASI PINJAM (EP & BVA)")
    for qty in [0, 1, 2, 3, 4, 5]:
        print(f"Input Durasi: {qty} jam => Output: {validate_duration(qty)}")

    # 2. PENGUJIAN DECISION TABLE
    print("\n[2] PENGUJIAN ATURAN BISNIS (DECISION TABLE)")
    print(f"(True, True, True)  => {validate_booking(True, True, True)}")
    print(f"(True, True, False) => {validate_booking(True, True, False)}")
    print(f"(True, False, True) => {validate_booking(True, False, True)}")
    print(f"(False, True, True) => {validate_booking(False, True, True)}")

    # 3. PENGUJIAN STATE TRANSITION
    print("\n[3] PENGUJIAN STATE TRANSITION (PERUBAHAN STATUS)")
    sys = RuangDiskusiSystem()
    
    # Skenario Valid (Dieksekusi berurutan dalam satu flow)
    print("--- Uji State Transition Valid ---")
    sys.set_state("AVAILABLE")
    print(f"State Awal   : {sys.state}")
    
    for ev in ["BOOK_ROOM", "CHECK_IN", "FINISH_USE"]:
        print(f"Event        : {ev}")
        success, msg = sys.handle_event(ev)
        res_str = "BERHASIL" if success else "GAGAL"
        print(f"Result       : {res_str} ({msg})")
        
    # Skenario Invalid 1
    print("\n--- Uji Transisi Invalid #1 ---")
    sys.set_state("AVAILABLE")
    print(f"State Awal   : {sys.state}")
    ev_inv1 = "CHECK_IN"
    print(f"Event        : {ev_inv1}")
    _, msg_inv1 = sys.handle_event(ev_inv1)
    print(f"Result       : GAGAL TRANSISI -> {msg_inv1}")

    # Skenario Invalid 2
    print("\n--- Uji Transisi Invalid #2 ---")
    sys.set_state("IN_USE")
    print(f"State Awal   : {sys.state}")
    ev_inv2 = "BOOK_ROOM"
    print(f"Event        : {ev_inv2}")
    _, msg_inv2 = sys.handle_event(ev_inv2)
    print(f"Result       : GAGAL TRANSISI -> {msg_inv2}")
    
    print("=" * 60)