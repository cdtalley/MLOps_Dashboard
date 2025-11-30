'use client'

import { motion } from 'framer-motion'
import { Zap, TrendingUp } from 'lucide-react'
import Navigation from '@/components/Navigation'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

export default function FeaturesPage() {
  const topFeatures = [
    { name: 'Contract_Month-to-month', importance: 0.245 },
    { name: 'tenure', importance: 0.189 },
    { name: 'TotalCharges', importance: 0.156 },
    { name: 'MonthlyCharges', importance: 0.134 },
    { name: 'PaymentMethod_Electronic check', importance: 0.098 },
    { name: 'OnlineSecurity_No', importance: 0.087 },
    { name: 'TechSupport_No', importance: 0.076 },
    { name: 'InternetService_Fiber optic', importance: 0.065 },
    { name: 'Contract_Two year', importance: 0.054 },
    { name: 'PaymentMethod_Bank transfer', importance: 0.043 },
  ]

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900">
      <Navigation />
      
      <div className="container mx-auto px-4 py-12">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="max-w-7xl mx-auto"
        >
          <div className="text-center mb-12">
            <Zap className="w-16 h-16 text-yellow-400 mx-auto mb-4" />
            <h1 className="text-5xl font-bold mb-4 gradient-text">
              Feature Importance Analysis
            </h1>
            <p className="text-xl text-gray-300">
              Understanding which features drive churn predictions
            </p>
          </div>

          {/* Feature Importance Chart */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="glass rounded-xl p-8 mb-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6">Top 10 Feature Importances</h2>
            <ResponsiveContainer width="100%" height={500}>
              <BarChart data={topFeatures} layout="vertical">
                <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                <XAxis type="number" stroke="#ffffff80" domain={[0, 0.3]} />
                <YAxis 
                  type="category" 
                  dataKey="name" 
                  stroke="#ffffff80" 
                  width={200}
                  tick={{ fill: '#ffffff80', fontSize: 12 }}
                />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: 'rgba(0,0,0,0.8)', 
                    border: '1px solid rgba(255,255,255,0.2)',
                    borderRadius: '8px',
                    color: '#fff'
                  }}
                  formatter={(value: number) => value.toFixed(3)}
                />
                <Bar dataKey="importance" fill="#667eea" radius={[0, 8, 8, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </motion.div>

          {/* Insights */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
            className="glass rounded-xl p-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6">Key Insights</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="bg-white/10 rounded-lg p-6">
                <TrendingUp className="w-8 h-8 text-yellow-400 mb-4" />
                <h3 className="text-lg font-semibold text-white mb-2">Contract Type</h3>
                <p className="text-gray-300 text-sm">
                  Month-to-month contracts are the strongest predictor of churn, indicating customers prefer flexibility.
                </p>
              </div>
              <div className="bg-white/10 rounded-lg p-6">
                <TrendingUp className="w-8 h-8 text-yellow-400 mb-4" />
                <h3 className="text-lg font-semibold text-white mb-2">Tenure</h3>
                <p className="text-gray-300 text-sm">
                  Customer tenure is inversely correlated with churn - longer relationships mean lower risk.
                </p>
              </div>
            </div>
          </motion.div>
        </motion.div>
      </div>
    </div>
  )
}



