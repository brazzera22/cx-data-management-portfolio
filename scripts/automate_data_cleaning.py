import pandas as pd
import os

RAW_PATH = "data/raw_cx_tickets.csv"
CLEAN_PATH = "data/clean_cx_tickets.csv"

def clean_and_validate_cx_data():
    print(f"Membaca data dari {RAW_PATH}...")
    df = pd.read_csv(RAW_PATH)
    initial_rows = len(df)

    # 1. Hapus data duplikat berdasarkan ticket_id
    df = df.drop_duplicates(subset=["ticket_id"], keep="first").copy()
    duplicates_removed = initial_rows - len(df)

    # 2. Standarisasi format teks (hapus spasi berlebih & Title Case)
    text_cols = ["agent_name", "channel", "issue_category", "priority", "status"]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip().str.title()

    # 3. Konversi kolom tanggal & hitung Resolution Time (menit)
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    df["resolved_at"] = pd.to_datetime(df["resolved_at"], errors="coerce")
    df["resolution_time_mins"] = (
        (df["resolved_at"] - df["created_at"]).dt.total_seconds() / 60
    ).round(2)

    # 4. Aturan SLA sederhana: High <= 240 menit (4 jam), Medium/Low <= 1440 menit (24 jam)
    def check_sla(row):
        if pd.isna(row["resolution_time_mins"]):
            return "In Progress"
        if row["priority"] == "High" and row["resolution_time_mins"] <= 240:
            return "Met"
        if row["priority"] in ["Medium", "Low"] and row["resolution_time_mins"] <= 1440:
            return "Met"
        return "Breached"

    df["sla_status"] = df.apply(check_sla, axis=1)

    # 5. Klasifikasi NPS
    def classify_nps(score):
        if pd.isna(score):
            return None
        if score >= 9:
            return "Promoter"
        if score >= 7:
            return "Passive"
        return "Detractor"

    df["nps_category"] = df["nps_score"].apply(classify_nps)

    # 6. Simpan hasil bersih
    os.makedirs(os.path.dirname(CLEAN_PATH), exist_ok=True)
    df.to_csv(CLEAN_PATH, index=False)

    print("=== RINGKASAN KUALITAS DATA ===")
    print(f"Baris awal       : {initial_rows}")
    print(f"Duplikat dihapus : {duplicates_removed}")
    print(f"Baris akhir      : {len(df)}")
    print(f"Data tersimpan di: {CLEAN_PATH}")

if __name__ == "__main__":
    clean_and_validate_cx_data()
