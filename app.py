"""
Flask Application untuk Sistem Prediksi Performa Akademik
Pre-trained Model dengan Dataset Real CSV

Kelompok:
- Ega Nur Fawwaz (2305110004)
- Rifdah Mayhasna Nur Alayya (2305110038)
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import os

app = Flask(__name__)

# Global variables
trained_model = None
model_data = None


class AcademicPredictor:
    """Model prediksi akademik dengan pre-trained capability"""
    
    def __init__(self):
        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2
        )
        self.feature_names = ['hours_studied', 'sleep_hours', 'attendance_percent', 'previous_scores']
        self.is_trained = False
        
    def load_dataset(self, csv_path='mahasiswa.csv'):
        """Load dataset dari CSV file"""
        try:
            # Read CSV with semicolon delimiter
            df = pd.read_csv(csv_path, delimiter=';')
            
            # Clean column names
            df.columns = df.columns.str.strip().str.lower()
            
            print(f"✅ Dataset loaded: {len(df)} baris")
            print(f"📊 Kolom: {list(df.columns)}")
            
            # Drop rows with missing values in required columns
            required_cols = self.feature_names + ['exam_score']
            df = df.dropna(subset=required_cols)
            
            print(f"✅ Data setelah cleaning: {len(df)} baris")
            
            return df
            
        except FileNotFoundError:
            print(f"❌ File {csv_path} tidak ditemukan!")
            return None
        except Exception as e:
            print(f"❌ Error loading dataset: {str(e)}")
            return None
    
    def train(self, df):
        """Training model dengan dataset"""
        X = df[self.feature_names]
        y = df['exam_score']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        print(f"📊 Training set: {len(X_train)} samples")
        print(f"📊 Testing set: {len(X_test)} samples")
        
        # Train model
        self.model.fit(X_train, y_train)
        y_pred = self.model.predict(X_test)
        
        # Calculate metrics
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        mape = np.mean(np.abs((y_test - y_pred) / y_test)) * 100
        
        metrics = {
            'mae': float(mae),
            'rmse': float(rmse),
            'r2': float(r2),
            'mape': float(mape),
            'train_samples': len(X_train),
            'test_samples': len(X_test),
            'total_samples': len(df)
        }
        
        # Feature importance
        importance = {
            name: float(imp) 
            for name, imp in zip(self.feature_names, self.model.feature_importances_)
        }
        importance = dict(sorted(importance.items(), key=lambda x: x[1], reverse=True))
        
        # Calculate statistics
        stats = {
            'hours_studied': {
                'min': float(df['hours_studied'].min()),
                'max': float(df['hours_studied'].max()),
                'mean': float(df['hours_studied'].mean())
            },
            'sleep_hours': {
                'min': float(df['sleep_hours'].min()),
                'max': float(df['sleep_hours'].max()),
                'mean': float(df['sleep_hours'].mean())
            },
            'attendance_percent': {
                'min': float(df['attendance_percent'].min()),
                'max': float(df['attendance_percent'].max()),
                'mean': float(df['attendance_percent'].mean())
            },
            'previous_scores': {
                'min': float(df['previous_scores'].min()),
                'max': float(df['previous_scores'].max()),
                'mean': float(df['previous_scores'].mean())
            },
            'exam_score': {
                'min': float(df['exam_score'].min()),
                'max': float(df['exam_score'].max()),
                'mean': float(df['exam_score'].mean())
            }
        }
        
        self.is_trained = True
        
        print("✅ Training selesai!")
        print(f"   R² Score: {r2:.3f}")
        print(f"   MAE: {mae:.3f}")
        
        return {
            'metrics': metrics,
            'feature_importance': importance,
            'stats': stats
        }
    
    def predict(self, hours_studied, sleep_hours, attendance_percent, previous_scores):
        """Prediksi untuk single student"""
        if not self.is_trained:
            raise ValueError("Model belum di-training")
        
        input_data = np.array([[hours_studied, sleep_hours, attendance_percent, previous_scores]])
        prediction = self.model.predict(input_data)[0]
        
        # Clip prediction to reasonable range (0-100)
        prediction = np.clip(prediction, 0, 100)
        
        return float(prediction)


def initialize_model():
    """Initialize dan train model saat aplikasi start"""
    global trained_model, model_data
    
    print("="*60)
    print("🚀 Initializing Academic Performance Predictor...")
    print("="*60)
    
    predictor = AcademicPredictor()
    
    # Load dataset
    print("\n📁 Loading dataset dari mahasiswa.csv...")
    df = predictor.load_dataset('mahasiswa.csv')
    
    if df is None:
        print("❌ Gagal load dataset!")
        return False
    
    # Train model
    print("\n⚙️ Training Random Forest model...")
    info = predictor.train(df)
    
    trained_model = predictor
    model_data = info
    
    print("\n" + "="*60)
    print("✅ Model Ready!")
    print(f"   Total Data: {info['metrics']['total_samples']}")
    print(f"   R² Score: {info['metrics']['r2']:.3f} ({info['metrics']['r2']*100:.1f}%)")
    print(f"   MAE: {info['metrics']['mae']:.3f}")
    print("="*60)
    
    return True


@app.route('/')
def index():
    """Halaman utama"""
    return render_template('index.html')


@app.route('/api/model-info', methods=['GET'])
def get_model_info():
    """API untuk mendapatkan info model"""
    if trained_model is None or model_data is None:
        return jsonify({'error': 'Model not initialized'}), 500
    
    return jsonify({
        'success': True,
        'model_trained': trained_model.is_trained,
        'metrics': model_data['metrics'],
        'feature_importance': model_data['feature_importance'],
        'stats': model_data['stats']
    })


@app.route('/api/predict', methods=['POST'])
def predict():
    """API untuk prediksi single student"""
    global trained_model
    
    try:
        if trained_model is None or not trained_model.is_trained:
            return jsonify({'error': 'Model not trained'}), 500
        
        data = request.get_json()
        
        # Extract dan validasi input
        hours_studied = float(data.get('hours_studied', 0))
        sleep_hours = float(data.get('sleep_hours', 0))
        attendance_percent = float(data.get('attendance_percent', 0))
        previous_scores = float(data.get('previous_scores', 0))
        
        # Validasi range
        if not (0 <= hours_studied <= 12):
            return jsonify({'error': 'Jam belajar harus antara 0-12'}), 400
        
        if not (4 <= sleep_hours <= 10):
            return jsonify({'error': 'Jam tidur harus antara 4-10'}), 400
        
        if not (50 <= attendance_percent <= 100):
            return jsonify({'error': 'Kehadiran harus antara 50-100%'}), 400
        
        if not (0 <= previous_scores <= 100):
            return jsonify({'error': 'Skor sebelumnya harus antara 0-100'}), 400
        
        # Prediksi
        prediction = trained_model.predict(hours_studied, sleep_hours, attendance_percent, previous_scores)
        
        # Interpretasi hasil
        interpretation = get_interpretation(prediction, hours_studied, sleep_hours, attendance_percent, previous_scores)
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2),
            'max_score': 100,
            'percentage': round(prediction, 1),
            'grade': get_grade(prediction),
            'interpretation': interpretation,
            'input': {
                'hours_studied': hours_studied,
                'sleep_hours': sleep_hours,
                'attendance_percent': attendance_percent,
                'previous_scores': previous_scores
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def get_grade(score):
    """Konversi skor ke grade (skala 0-100)"""
    
    if score >= 85:
        return 'A'
    elif score >= 70:
        return 'B'
    elif score >= 55:
        return 'C'
    elif score >= 40:
        return 'D'
    else:
        return 'E'


def get_interpretation(score, hours, sleep, attendance, previous):
    """Generate interpretasi hasil prediksi (skala 0-100)"""
    
    if score >= 85:
        status = "Sangat Baik! 🌟"
        msg = "Performa akademik Anda excellent. Pertahankan pola belajar ini!"
    elif score >= 70:
        status = "Baik! 👍"
        msg = "Performa akademik Anda di atas rata-rata. Ada ruang untuk improvement."
    elif score >= 55:
        status = "Cukup 📚"
        msg = "Performa akademik Anda memadai, tapi bisa ditingkatkan lagi."
    else:
        status = "Perlu Perbaikan ⚠️"
        msg = "Performa akademik perlu ditingkatkan. Pertimbangkan untuk menambah jam belajar."
    
    # Recommendations
    recommendations = []
    
    if hours < 6:
        recommendations.append("Tingkatkan jam belajar minimal 6-8 jam per hari")
    
    if sleep < 6:
        recommendations.append("Tingkatkan jam tidur minimal 7-8 jam untuk performa optimal")
    
    if attendance < 80:
        recommendations.append("Tingkatkan kehadiran minimal 80% untuk hasil lebih baik")
    
    if previous < 50:
        recommendations.append("Fokus memperbaiki pemahaman materi dasar dari skor sebelumnya")
    
    return {
        'status': status,
        'message': msg,
        'recommendations': recommendations if recommendations else ["Pertahankan pola belajar Anda!"]
    }


# Error handlers
@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500


# Initialize model saat aplikasi start
with app.app_context():
    success = initialize_model()
    if not success:
        print("⚠️ WARNING: Model initialization failed!")


if __name__ == '__main__':
    app.run(debug=True)