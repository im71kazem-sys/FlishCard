-- 1. جدول المؤلفين (المداخل الاستنادية الموحدة)
CREATE TABLE Authors (
    author_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(255) NOT NULL,
    birth_death_dates VARCHAR(100),
    notes TEXT
);

-- 2. جدول المخطوطات (واجهة المخطوط 📜)
CREATE TABLE Manuscripts (
    ms_id INT PRIMARY KEY AUTO_INCREMENT,
    author_id INT,
    title VARCHAR(500),
    script_type VARCHAR(100), -- لنظام الـ OCR الصعب
    incipit TEXT,              -- بداية المخطوط
    explicit TEXT,             -- نهاية المخطوط
    scribe_name VARCHAR(255),  -- الناسخ
    page_count INT,
    condition_notes TEXT,
    marc_export_raw TEXT,      -- تخزين التيجان جاهزة للتصدير
    rights_header VARCHAR(255) DEFAULT 'Emad Kadhem Al-Saadi 2026',
    FOREIGN KEY (author_id) REFERENCES Authors(author_id)
);

-- 3. جدول الكتب (واجهة الكتاب 📖)
CREATE TABLE Books (
    book_id INT PRIMARY KEY AUTO_INCREMENT,
    author_id INT,
    title VARCHAR(500),
    isbn VARCHAR(20),
    publisher VARCHAR(255),
    pub_year INT,
    edition VARCHAR(50),
    rights_header VARCHAR(255) DEFAULT 'Emad Kadhem Al-Saadi 2026',
    FOREIGN KEY (author_id) REFERENCES Authors(author_id)
);
