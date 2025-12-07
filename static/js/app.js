// App.js - Disesuaikan dengan HTML yang ada

console.log('✅ app.js loaded!');

// Load model info saat page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('✅ DOM loaded, starting...');
    loadModelInfo();
});

// Load model information
async function loadModelInfo() {
    console.log('📡 Fetching model info...');
    
    try {
        const response = await fetch('/api/model-info');
        console.log('Response status:', response.status);
        
        const data = await response.json();
        console.log('✅ Data received:', data);

        if (data.success) {
            displayModelStatus(data);
            displayPerformance(data.metrics);
            displayFeatureImportance(data.feature_importance);
        } else {
            showError('Gagal memuat informasi model');
        }
    } catch (error) {
        console.error('❌ Error loading model info:', error);
        const statusEl = document.getElementById('modelStatus');
        if (statusEl) {
            statusEl.innerHTML = `<span style="color: red;">❌ Error: ${error.message}</span>`;
        }
    }
}

// Display model status
function displayModelStatus(data) {
    const statusEl = document.getElementById('modelStatus');
    if (!statusEl) {
        console.error('Element modelStatus not found!');
        return;
    }
    
    statusEl.innerHTML = `
        <div style="padding: 15px; background: #d4edda; border-radius: 10px; color: #155724;">
            <strong>✅ Model Siap Digunakan</strong><br>
            Model telah di-training dengan <strong>${data.metrics.total_samples}</strong> data mahasiswa<br>
            Akurasi: <strong>${(data.metrics.r2 * 100).toFixed(1)}%</strong> | 
            MAE: <strong>${data.metrics.mae.toFixed(2)}</strong>
        </div>
    `;
}

// Display performance
function displayPerformance(metrics) {
    const perfEl = document.getElementById('modelPerformance');
    if (!perfEl) {
        console.error('Element modelPerformance not found!');
        return;
    }
    
    perfEl.innerHTML = `
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                <div style="font-size: 0.9em; opacity: 0.9;">R² Score</div>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">${(metrics.r2 * 100).toFixed(1)}%</div>
                <div style="font-size: 0.85em;">Model Accuracy</div>
            </div>
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                <div style="font-size: 0.9em; opacity: 0.9;">MAE</div>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">${metrics.mae.toFixed(2)}</div>
                <div style="font-size: 0.85em;">Mean Absolute Error</div>
            </div>
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                <div style="font-size: 0.9em; opacity: 0.9;">RMSE</div>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">${metrics.rmse.toFixed(2)}</div>
                <div style="font-size: 0.85em;">Root Mean Square Error</div>
            </div>
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                <div style="font-size: 0.9em; opacity: 0.9;">Data Training</div>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">${metrics.total_samples}</div>
                <div style="font-size: 0.85em;">Total Samples</div>
            </div>
        </div>
    `;
}

// Display feature importance
function displayFeatureImportance(importance) {
    const featEl = document.getElementById('featureImportance');
    if (!featEl) {
        console.error('Element featureImportance not found!');
        return;
    }
    
    const featureNames = {
        'hours_studied': '📚 Jam Belajar per Hari',
        'sleep_hours': '😴 Jam Tidur per Hari',
        'attendance_percent': '✅ Persentase Kehadiran',
        'previous_scores': '📊 Skor Ujian Sebelumnya'
    };
    
    let html = '';
    let rank = 1;
    
    for (const [feature, value] of Object.entries(importance)) {
        const percentage = (value * 100).toFixed(1);
        const displayName = featureNames[feature] || feature;
        
        html += `
            <div style="margin: 20px 0;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                    <strong>${rank}. ${displayName}</strong>
                    <strong style="color: #667eea;">${percentage}%</strong>
                </div>
                <div style="background: #f0f0f0; border-radius: 10px; height: 30px; overflow: hidden;">
                    <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); height: 100%; width: ${percentage}%; display: flex; align-items: center; padding: 0 10px; color: white; font-weight: 600; font-size: 0.9em;">
                        ${percentage}%
                    </div>
                </div>
            </div>
        `;
        rank++;
    }
    
    featEl.innerHTML = html;
}

// FUNCTION PREDICT (dipanggil dari HTML onclick)
async function predictScore() {
    console.log('🔮 predictScore called!');
    
    // Get input values (sesuai ID di HTML Anda)
    const hours = parseFloat(document.getElementById('study_hours').value);
    const sleep = parseFloat(document.getElementById('sleep_hours').value);
    const attendance = parseFloat(document.getElementById('attendance').value);
    const previousScores = parseFloat(document.getElementById('prev_score').value);
    
    console.log('Input values:', { hours, sleep, attendance, previousScores });
    
    // Validate
    if (isNaN(hours) || hours < 0 || hours > 12) {
        alert('Jam belajar harus antara 0-12');
        return;
    }
    
    if (isNaN(sleep) || sleep < 4 || sleep > 10) {
        alert('Jam tidur harus antara 4-10');
        return;
    }
    
    if (isNaN(attendance) || attendance < 50 || attendance > 100) {
        alert('Kehadiran harus antara 50-100%');
        return;
    }
    
    if (isNaN(previousScores) || previousScores < 0 || previousScores > 100) {
        alert('Skor sebelumnya harus antara 0-100');
        return;
    }
    
    // Show loading
    const resultCard = document.getElementById('resultCard');
    const outputDiv = document.getElementById('predictionOutput');
    
    if (resultCard) resultCard.classList.remove('hidden');
    if (outputDiv) outputDiv.innerHTML = '<p style="text-align: center;">⏳ Memproses prediksi...</p>';
    
    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                hours_studied: hours,
                sleep_hours: sleep,
                attendance_percent: attendance,
                previous_scores: previousScores
            })
        });
        
        const data = await response.json();
        console.log('Prediction result:', data);
        
        if (data.success) {
            displayPredictionResult(data);
        } else {
            alert('Error: ' + data.error);
        }
        
    } catch (error) {
        console.error('Prediction error:', error);
        alert('Terjadi kesalahan saat prediksi: ' + error.message);
    }
}

// Display prediction result
function displayPredictionResult(data) {
    const resultCard = document.getElementById('resultCard');
    const outputDiv = document.getElementById('predictionOutput');
    
    if (!resultCard || !outputDiv) {
        console.error('Result elements not found!');
        return;
    }
    
    // Grade color
    let gradeColor = '#28a745';
    if (data.grade === 'B') gradeColor = '#17a2b8';
    else if (data.grade === 'C') gradeColor = '#ffc107';
    else if (data.grade === 'D' || data.grade === 'E') gradeColor = '#dc3545';
    
    outputDiv.innerHTML = `
        <div style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); color: white; padding: 40px; border-radius: 15px; text-align: center;">
            <div style="font-size: 1.2em; opacity: 0.95; margin-bottom: 10px;">Prediksi Skor Ujian</div>
            <div style="font-size: 5em; font-weight: 700; margin: 20px 0; text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);">
                ${data.prediction}
            </div>
            <div style="font-size: 1.2em; opacity: 0.95; margin-bottom: 10px;">dari maksimal 100 poin</div>
            
            <div style="display: inline-block; background: ${gradeColor}; padding: 10px 25px; border-radius: 25px; font-size: 1.5em; font-weight: 700; margin: 15px 0;">
                Grade: ${data.grade} (${data.percentage}%)
            </div>
            
            <div style="background: rgba(255, 255, 255, 0.15); padding: 20px; border-radius: 12px; margin-top: 25px; text-align: left;">
                <h4>${data.interpretation.status}</h4>
                <p style="margin-bottom: 15px;">${data.interpretation.message}</p>
                
                <div style="margin-top: 20px;">
                    <strong>💡 Rekomendasi:</strong>
                    <ul style="margin-top: 10px; list-style: none; padding: 0;">
                        ${data.interpretation.recommendations.map(rec => `<li style="padding: 5px 0; padding-left: 20px; position: relative;"><span style="position: absolute; left: 0;">→</span>${rec}</li>`).join('')}
                    </ul>
                </div>
            </div>
            
            <div style="margin-top: 25px; padding-top: 20px; border-top: 2px solid rgba(255,255,255,0.3);">
                <strong>📋 Input Data:</strong><br>
                📚 Jam Belajar: ${data.input.hours_studied} jam<br>
                😴 Jam Tidur: ${data.input.sleep_hours} jam<br>
                ✅ Kehadiran: ${data.input.attendance_percent}%<br>
                📊 Skor Sebelumnya: ${data.input.previous_scores}/100
            </div>
        </div>
    `;
    
    resultCard.classList.remove('hidden');
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

console.log('✅ app.js fully loaded!');