'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Brain, Zap, TrendingUp, AlertTriangle, CheckCircle } from 'lucide-react'
import Navigation from '@/components/Navigation'
import axios from 'axios'

export default function PredictorPage() {
  const [formData, setFormData] = useState({
    tenure: 12,
    MonthlyCharges: 50,
    TotalCharges: 500,
    Contract: 'Month-to-month',
    PaymentMethod: 'Electronic check',
    InternetService: 'DSL',
    PhoneService: 'Yes',
    OnlineSecurity: 'No',
    TechSupport: 'No',
  })
  
  const [prediction, setPrediction] = useState<any>(null)
  const [loading, setLoading] = useState(false)

  const handlePredict = async () => {
    setLoading(true)
    try {
      const response = await axios.post('/api/predict', formData)
      setPrediction(response.data)
    } catch (error) {
      console.error('Prediction error:', error)
      setPrediction({ error: 'Prediction failed. Please try again.' })
    } finally {
      setLoading(false)
    }
  }

  const churnProbability = prediction?.probability ? prediction.probability * 100 : 0
  const isHighRisk = churnProbability > 70

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900">
      <Navigation />
      
      <div className="container mx-auto px-4 py-12">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="max-w-6xl mx-auto"
        >
          <div className="text-center mb-12">
            <motion.div
              initial={{ scale: 0 }}
              animate={{ scale: 1 }}
              transition={{ type: 'spring' }}
              className="inline-block mb-4"
            >
              <Brain className="w-16 h-16 text-yellow-400" />
            </motion.div>
            <h1 className="text-5xl font-bold mb-4 gradient-text">
              Churn Prediction Model
            </h1>
            <p className="text-xl text-gray-300">
              Enter customer information to predict churn probability
            </p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Input Form */}
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              className="glass rounded-xl p-8"
            >
              <h2 className="text-2xl font-semibold mb-6 text-white">Customer Information</h2>
              
              <div className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Tenure (months): {formData.tenure}
                  </label>
                  <input
                    type="range"
                    min="0"
                    max="72"
                    value={formData.tenure}
                    onChange={(e) => setFormData({ ...formData, tenure: parseInt(e.target.value) })}
                    className="w-full"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Monthly Charges ($): {formData.MonthlyCharges}
                  </label>
                  <input
                    type="range"
                    min="18"
                    max="120"
                    value={formData.MonthlyCharges}
                    onChange={(e) => setFormData({ ...formData, MonthlyCharges: parseInt(e.target.value) })}
                    className="w-full"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Total Charges ($)
                  </label>
                  <input
                    type="number"
                    value={formData.TotalCharges}
                    onChange={(e) => setFormData({ ...formData, TotalCharges: parseFloat(e.target.value) })}
                    className="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Contract Type
                  </label>
                  <select
                    value={formData.Contract}
                    onChange={(e) => setFormData({ ...formData, Contract: e.target.value })}
                    className="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white"
                  >
                    <option value="Month-to-month">Month-to-month</option>
                    <option value="One year">One year</option>
                    <option value="Two year">Two year</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Payment Method
                  </label>
                  <select
                    value={formData.PaymentMethod}
                    onChange={(e) => setFormData({ ...formData, PaymentMethod: e.target.value })}
                    className="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white"
                  >
                    <option value="Electronic check">Electronic check</option>
                    <option value="Mailed check">Mailed check</option>
                    <option value="Bank transfer (automatic)">Bank transfer (automatic)</option>
                    <option value="Credit card (automatic)">Credit card (automatic)</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Internet Service
                  </label>
                  <select
                    value={formData.InternetService}
                    onChange={(e) => setFormData({ ...formData, InternetService: e.target.value })}
                    className="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white"
                  >
                    <option value="DSL">DSL</option>
                    <option value="Fiber optic">Fiber optic</option>
                    <option value="No">No</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Phone Service
                  </label>
                  <div className="flex gap-4">
                    {['Yes', 'No'].map((option) => (
                      <button
                        key={option}
                        onClick={() => setFormData({ ...formData, PhoneService: option })}
                        className={`flex-1 px-4 py-2 rounded-lg transition-colors ${
                          formData.PhoneService === option
                            ? 'bg-gradient-primary text-white'
                            : 'bg-white/10 text-gray-300 hover:bg-white/20'
                        }`}
                      >
                        {option}
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              <motion.button
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                onClick={handlePredict}
                disabled={loading}
                className="w-full mt-8 px-6 py-4 bg-gradient-primary text-white rounded-lg font-semibold text-lg shadow-lg hover:shadow-xl transition-shadow flex items-center justify-center gap-2 disabled:opacity-50"
              >
                {loading ? (
                  <>
                    <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
                    Predicting...
                  </>
                ) : (
                  <>
                    <Zap className="w-5 h-5" />
                    Predict Churn
                  </>
                )}
              </motion.button>
            </motion.div>

            {/* Results */}
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              className="glass rounded-xl p-8"
            >
              <h2 className="text-2xl font-semibold mb-6 text-white">Prediction Results</h2>
              
              {prediction ? (
                prediction.error ? (
                  <div className="text-red-400">{prediction.error}</div>
                ) : (
                  <>
                    {/* Gauge Chart */}
                    <div className="mb-8">
                      <div className="relative w-64 h-64 mx-auto">
                        <svg className="transform -rotate-90 w-64 h-64">
                          <circle
                            cx="128"
                            cy="128"
                            r="100"
                            stroke="rgba(255,255,255,0.1)"
                            strokeWidth="20"
                            fill="none"
                          />
                          <circle
                            cx="128"
                            cy="128"
                            r="100"
                            stroke={isHighRisk ? '#ef4444' : churnProbability > 30 ? '#f59e0b' : '#10b981'}
                            strokeWidth="20"
                            fill="none"
                            strokeDasharray={`${churnProbability * 6.28} 628`}
                            className="transition-all duration-1000"
                          />
                        </svg>
                        <div className="absolute inset-0 flex items-center justify-center">
                          <div className="text-center">
                            <div className="text-5xl font-bold text-white">
                              {churnProbability.toFixed(1)}%
                            </div>
                            <div className="text-sm text-gray-400">Churn Risk</div>
                          </div>
                        </div>
                      </div>
                    </div>

                    {/* Metrics */}
                    <div className="grid grid-cols-2 gap-4 mb-6">
                      <div className="bg-white/10 rounded-lg p-4 text-center">
                        <div className="text-2xl font-bold text-white">
                          {prediction.prediction === 1 ? '⚠️' : '✅'}
                        </div>
                        <div className="text-sm text-gray-300 mt-2">
                          {prediction.prediction === 1 ? 'High Risk' : 'Low Risk'}
                        </div>
                      </div>
                      <div className="bg-white/10 rounded-lg p-4 text-center">
                        <div className="text-2xl font-bold text-white">
                          {(prediction.confidence * 100).toFixed(1)}%
                        </div>
                        <div className="text-sm text-gray-300 mt-2">Confidence</div>
                      </div>
                    </div>

                    {/* Recommendations */}
                    <div className={`rounded-lg p-6 ${
                      isHighRisk ? 'bg-red-500/20 border border-red-500/50' : 'bg-green-500/20 border border-green-500/50'
                    }`}>
                      <div className="flex items-start gap-3">
                        {isHighRisk ? (
                          <AlertTriangle className="w-6 h-6 text-red-400 flex-shrink-0 mt-1" />
                        ) : (
                          <CheckCircle className="w-6 h-6 text-green-400 flex-shrink-0 mt-1" />
                        )}
                        <div>
                          <h3 className="font-semibold text-white mb-2">
                            {isHighRisk ? 'High Churn Risk Detected!' : 'Low Churn Risk'}
                          </h3>
                          <p className="text-sm text-gray-300">
                            {isHighRisk
                              ? 'Recommended actions: Offer retention incentives, assign dedicated account manager, proactive outreach within 24 hours.'
                              : 'Continue with regular engagement and look for upselling opportunities.'}
                          </p>
                        </div>
                      </div>
                    </div>
                  </>
                )
              ) : (
                <div className="text-center text-gray-400 py-12">
                  <Brain className="w-16 h-16 mx-auto mb-4 opacity-50" />
                  <p>Enter customer information and click "Predict Churn" to see results</p>
                </div>
              )}
            </motion.div>
          </div>
        </motion.div>
      </div>
    </div>
  )
}



