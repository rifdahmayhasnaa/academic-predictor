"""
Script untuk konversi dataset dari skala 15-55 ke 0-100

Kelompok:
- Ega Nur Fawwaz (2305110004)
- Rifdah Mayhasna Nur Alayya (2305110038)
"""

import pandas as pd
import numpy as np

def convert_scale(value, old_min=15, old_max=55, new_min=0, new_max=100):
    """
    Konversi nilai dari skala lama ke skala baru
    Formula: new_value = ((value - old_min) / (old_max - old_min)) * (new_max - new_min) + new_min
    """
    return ((value - old_min) / (old_max - old_min)) * (new_max - new_min) + new_min

def main():
    print("="*60)
    print("🔄 KONVERSI DATASET KE SKALA 0-100")
    print("="*60)
    
    # Load CSV
    print("\n📁 Loading mahasiswa.csv...")
    try:
        df = pd.read_csv('mahasiswa.csv', delimiter=';')
        print(f"✅ Dataset loaded: {len(df)} baris")
    except FileNotFoundError:
        print("❌ File mahasiswa.csv tidak ditemukan!")
        return
    
    # Tampilkan info sebelum konversi
    print("\n📊 SEBELUM KONVERSI:")
    print(f"   previous_scores: {df['previous_scores'].min():.1f} - {df['previous_scores'].max():.1f}")
    print(f"   exam_score: {df['exam_score'].min():.1f} - {df['exam_score'].max():.1f}")
    
    # Backup kolom asli
    df['previous_scores_original'] = df['previous_scores'].copy()
    df['exam_score_original'] = df['exam_score'].copy()
    
    # Konversi previous_scores dari 15-55 ke 0-100
    print("\n⚙️ Mengkonversi previous_scores...")
    df['previous_scores'] = df['previous_scores'].apply(
        lambda x: convert_scale(x, old_min=15, old_max=55, new_min=0, new_max=100)
    )
    
    # Konversi exam_score dari 15-55 ke 0-100
    print("⚙️ Mengkonversi exam_score...")
    df['exam_score'] = df['exam_score'].apply(
        lambda x: convert_scale(x, old_min=15, old_max=55, new_min=0, new_max=100)
    )
    
    # Tampilkan info setelah konversi
    print("\n📊 SETELAH KONVERSI:")
    print(f"   previous_scores: {df['previous_scores'].min():.1f} - {df['previous_scores'].max():.1f}")
    print(f"   exam_score: {df['exam_score'].min():.1f} - {df['exam_score'].max():.1f}")
    
    # Tampilkan contoh konversi
    print("\n📋 CONTOH KONVERSI (5 data pertama):")
    print("-"*60)
    sample = df[['previous_scores_original', 'previous_scores', 'exam_score_original', 'exam_score']].head(5)
    sample.columns = ['Prev Score (15-55)', 'Prev Score (0-100)', 'Exam Score (15-55)', 'Exam Score (0-100)']
    print(sample.to_string(index=False))
    
    # Hapus kolom backup
    df = df.drop(columns=['previous_scores_original', 'exam_score_original'])
    
    # Save ke file baru
    output_file = 'mahasiswa_converted.csv'
    print(f"\n💾 Menyimpan ke {output_file}...")
    df.to_csv(output_file, sep=';', index=False)
    
    print("\n" + "="*60)
    print("✅ KONVERSI SELESAI!")
    print("="*60)
    print(f"📄 File baru: {output_file}")
    print(f"📊 Total data: {len(df)} baris")
    print("\n🔄 Langkah selanjutnya:")
    print("   1. Rename file:")
    print("      - mahasiswa.csv → mahasiswa_old.csv (backup)")
    print("      - mahasiswa_converted.csv → mahasiswa.csv")
    print("   2. Restart aplikasi Flask")
    print("   3. Model akan otomatis re-training dengan data baru")
    print("="*60)

if __name__ == "__main__":
    main()