"""
Script untuk training model dari CSV real (OPSIONAL)
Jika Anda punya dataset real, gunakan script ini untuk training

Kelompok:
- Ega Nur Fawwaz (2305110004)
- Rifdah Mayhasna Nur Alayya (2305110038)
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle
import os


def train_from_csv(csv_file='student_data.csv'):
    """
    Training model dari file CSV dan save ke file .pkl
    
    Args:
        csv_file (str): Path ke file CSV
    """
    
    print("="*60)
    print("🎓 TRAINING MODEL DARI CSV")
    print("="*60)
    
    # Load data
    print(f"\n📁 Loading data dari {csv_file}...")
    try:
        df = pd.read_csv(csv_file)
        df.columns = df.columns.str.strip().str.lower()
        print(f"✅ Data loaded: {len(df)} baris")
    except FileNotFoundError:
        print(f"❌ File {csv_file} tidak ditemukan!")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {str(e)}")
        return None
    
    # Validasi kolom
    required_cols = ['hours_studied', 'sleep_hours', 'attendance_percent', 'exam_score']
    missing_cols = set(required_cols) - set(df.columns)
    
    if missing_cols:
        print(f"❌ Kolom yang hilang: {missing_cols}")
        return None
    
    # Drop null values
    df = df.dropna(subset=required_cols)
    print(f"📊 Data setelah cleaning: {len(df)} baris")
    
    # Statistics
    print("\n📈 STATISTIK DATA:")
    print(df[required_cols].describe())
    
    # Prepare features
    X = df[['hours_studied', 'sleep_hours', 'attendance_percent']]
    y = df['exam_score']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"\n🔄 Data Split:")
    print(f"   - Training: {len(X_train)} samples")
    print(f"   - Testing: {len(X_test)} samples")
    
    # Create and train model
    print("\n⚙️ Training Random Forest model...")
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2
    )
    
    model.fit(X_train, y_train)
    print("✅ Training selesai!")
    
    # Evaluate
    y_pred = model.predict(X_test)
    
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    mape = np.mean(np.abs((y_test - y_pred) / y_test)) * 100
    
    print("\n" + "="*60)
    print("📊 PERFORMA MODEL")
    print("="*60)
    print(f"MAE (Mean Absolute Error)     : {mae:.3f}")
    print(f"RMSE (Root Mean Square Error) : {rmse:.3f}")
    print(f"R² Score                      : {r2:.3f} ({r2*100:.1f}%)")
    print(f"MAPE (Mean Absolute % Error)  : {mape:.2f}%")
    print("="*60)
    
    # Feature importance
    feature_importance = dict(zip(
        ['hours_studied', 'sleep_hours', 'attendance_percent'],
        model.feature_importances_
    ))
    
    print("\n🎯 FEATURE IMPORTANCE:")
    for feature, importance in sorted(feature_importance.items(), key=lambda x: x[1], reverse=True):
        bar = "█" * int(importance * 50)
        print(f"  {feature:20} : {bar} {importance*100:.2f}%")
    
    # Save model
    model_data = {
        'model': model,
        'feature_names': ['hours_studied', 'sleep_hours', 'attendance_percent'],
        'metrics': {
            'mae': float(mae),
            'rmse': float(rmse),
            'r2': float(r2),
            'mape': float(mape),
            'train_samples': len(X_train),
            'test_samples': len(X_test),
            'total_samples': len(df)
        },
        'feature_importance': feature_importance
    }
    
    output_file = 'trained_model.pkl'
    with open(output_file, 'wb') as f:
        pickle.dump(model_data, f)
    
    print(f"\n💾 Model disimpan ke: {output_file}")
    print("="*60)
    
    return model_data


def load_trained_model(model_file='trained_model.pkl'):
    """
    Load model yang sudah di-training
    
    Args:
        model_file (str): Path ke file model .pkl
        
    Returns:
        dict: Model data
    """
    try:
        with open(model_file, 'rb') as f:
            model_data = pickle.load(f)
        print(f"✅ Model loaded dari {model_file}")
        return model_data
    except FileNotFoundError:
        print(f"❌ File {model_file} tidak ditemukan!")
        return None
    except Exception as e:
        print(f"❌ Error loading model: {str(e)}")
        return None


def predict_single(model_data, hours_studied, sleep_hours, attendance_percent):
    """
    Prediksi untuk single student
    
    Args:
        model_data (dict): Model yang sudah di-load
        hours_studied (float): Jam belajar
        sleep_hours (float): Jam tidur
        attendance_percent (float): Kehadiran
        
    Returns:
        float: Prediksi skor
    """
    model = model_data['model']
    input_data = np.array([[hours_studied, sleep_hours, attendance_percent]])
    prediction = model.predict(input_data)[0]
    return float(np.clip(prediction, 15, 55))


if __name__ == "__main__":
    # Training dari CSV
    model_data = train_from_csv('student_data.csv')
    
    if model_data:
        print("\n" + "="*60)
        print("🔮 TEST PREDIKSI")
        print("="*60)
        
        # Test cases
        test_cases = [
            {"hours": 8, "sleep": 7, "attendance": 85, "name": "Mahasiswa Rajin"},
            {"hours": 10, "sleep": 6, "attendance": 95, "name": "Mahasiswa Sangat Rajin"},
            {"hours": 5, "sleep": 8, "attendance": 70, "name": "Mahasiswa Biasa"},
        ]
        
        for case in test_cases:
            prediction = predict_single(
                model_data,
                case["hours"],
                case["sleep"],
                case["attendance"]
            )
            
            print(f"\n{case['name']}:")
            print(f"  📚 Jam Belajar : {case['hours']} jam")
            print(f"  😴 Jam Tidur   : {case['sleep']} jam")
            print(f"  ✅ Kehadiran   : {case['attendance']}%")
            print(f"  ➜ Prediksi     : {prediction:.2f}/55")
        
        print("\n" + "="*60)
        print("✅ Model siap digunakan!")
        print("💡 Untuk menggunakan di Flask app, modify app.py")
        print("   untuk load dari 'trained_model.pkl'")
        print("="*60)