# ============================================================
# مشروع: نظام الفهرسة العالمي - عماد كاظم السعدي 2026
# الربط الاستنادي الموحد (Authors + Manuscripts + Books)
# All Rights Reserved: Emad Kadhem Al-Saadi 2026 ©
# ============================================================

import sqlite3

class GlobalCatalogSystem:
    def __init__(self, db_name="Universal_Catalog_2026.db"):
        self.db_name = db_name
        self.rights = "© عماد كاظم السعدي 2026"
        self._initialize_database()

    def _initialize_database(self):
        """بناء الجداول الاستنادية (التي صممتها أنت) داخل SQLite"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # تفعيل دعم العلاقات (Foreign Keys) في SQLite
        cursor.execute("PRAGMA foreign_keys = ON;")

        # 1. جدول المؤلفين (المداخل الاستنادية الموحدة)
        cursor.execute('''CREATE TABLE IF NOT EXISTS Authors (
            author_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            birth_death_dates TEXT,
            notes TEXT)''')

        # 2. جدول المخطوطات 📜 (واجهة المخطوط)
        cursor.execute('''CREATE TABLE IF NOT EXISTS Manuscripts (
            ms_id INTEGER PRIMARY KEY AUTOINCREMENT,
            author_id INTEGER,
            title TEXT,
            script_type TEXT,
            incipit TEXT,
            explicit TEXT,
            scribe_name TEXT,
            page_count INTEGER,
            rights_header TEXT DEFAULT 'Emad Kadhem Al-Saadi 2026',
            FOREIGN KEY (author_id) REFERENCES Authors(author_id))''')

        # 3. جدول الكتب 📖 (واجهة الكتاب)
        cursor.execute('''CREATE TABLE IF NOT EXISTS Books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            author_id INTEGER,
            title TEXT,
            isbn TEXT,
            publisher TEXT,
            pub_year INTEGER,
            rights_header TEXT DEFAULT 'Emad Kadhem Al-Saadi 2026',
            FOREIGN KEY (author_id) REFERENCES Authors(author_id))''')

        conn.commit()
        conn.close()
        print(f"✅ تم تفعيل النظام بنجاح - {self.rights}")

# تشغيل النظام
if __name__ == "__main__":
    app = GlobalCatalogSystem()
