import psycopg2
import sys

# Docker Container'a Bağlantı Ayarları
DB_PARAMS = {
    "host": "127.0.0.1",
    "port": 5432,
    "database": "neuralift_db",
    "user": "furkan",
    "password": "super_secret_password"
}

def build_architecture():
    try:
        conn = psycopg2.connect(**DB_PARAMS)
        cur = conn.cursor()
        
        print("[SİSTEM] Eski tablolar temizleniyor (Sıfırdan kurulum)...")
        cur.execute("DROP TABLE IF EXISTS turnstile_logs CASCADE;")
        cur.execute("DROP TABLE IF EXISTS workout_plans CASCADE;")
        cur.execute("DROP TABLE IF EXISTS users CASCADE;")
        
        print("[SİSTEM] 'users' tablosu (Kimlik) kuruluyor...")
        cur.execute("""
            CREATE TABLE users (
                id SERIAL PRIMARY KEY,
                full_name VARCHAR(50) NOT NULL,
                role VARCHAR(20) DEFAULT 'member',
                status VARCHAR(20) DEFAULT 'active'
            );
        """)
        
        print("[SİSTEM] 'workout_plans' tablosu (AI Operasyonları) kuruluyor...")
        cur.execute("""
            CREATE TABLE workout_plans (
                id SERIAL PRIMARY KEY,
                user_id INT REFERENCES users(id) ON DELETE CASCADE,
                plan_type VARCHAR(50),
                ai_notes TEXT
            );
        """)
        
        print("[SİSTEM] 'turnstile_logs' tablosu (Giriş/Çıkış) kuruluyor...")
        cur.execute("""
            CREATE TABLE turnstile_logs (
                id SERIAL PRIMARY KEY,
                user_id INT REFERENCES users(id) ON DELETE CASCADE,
                entry_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        print("[SİSTEM] Test verileri enjekte ediliyor...")
        # Kimlikleri oluştur (ID 1: Remzi, ID 2: Ali)
        cur.execute("INSERT INTO users (full_name, role, status) VALUES ('Remzi', 'admin', 'active');")
        cur.execute("INSERT INTO users (full_name, role, status) VALUES ('Ali', 'member', 'active');")
        
        # Bu kimliklere bağlı spor planlarını oluştur
        cur.execute("INSERT INTO workout_plans (user_id, plan_type, ai_notes) VALUES (1, 'Kuvvet', 'Admin Planı');")
        cur.execute("INSERT INTO workout_plans (user_id, plan_type, ai_notes) VALUES (2, 'Kardiyo', 'Başlangıç');")
        
        conn.commit()
        cur.close()
        conn.close()
        print("\n\033[32m[BAŞARILI] NeuraLift Veritabanı Mimarisi Kusursuz Şekilde Kuruldu.\033[0m")
    except Exception as e:
        print(f"\n\033[31m[HATA] Veritabanı kurulumu başarısız:\033[0m {e}")
        sys.exit(1)

if __name__ == "__main__":
    build_architecture()