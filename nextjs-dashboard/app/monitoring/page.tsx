'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Activity, AlertTriangle, CheckCircle, TrendingUp } from 'lucide-react'
import Navigation from '@/components/Navigation'
import MetricCard from '@/components/MetricCard'
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts'

export default function MonitoringPage() {
  const [metrics, setMetrics] = useState({
    predictions: 12543,
    latency: 45,
    errorRate: 0.2,
    driftScore: 0.15,
  })

  // Sample time series data
  const predictionVolumeData = Array.from({ length: 30 }, (_, i) => ({
    day: `Day ${i + 1}`,
    predictions: 400 + Math.random() * 200,
  }))

  const latencyData = Array.from({ length: 30 }, (_, i) => ({
    day: `Day ${i + 1}`,
    latency: 40 + Math.random() * 10,
  }))

  const driftData = [
    { feature: 'Tenure', score: 0.12, status: 'normal' },
    { feature: 'MonthlyCharges', score: 0.18, status: 'normal' },
    { feature: 'TotalCharges', score: 0.15, status: 'normal' },
    { feature: 'Contract', score: 0.08, status: 'normal' },
    { feature: 'PaymentMethod', score: 0.22, status: 'warning' },
  ]

  useEffect(() => {
    // Simulate real-time updates
    const interval = setInterval(() => {
      setMetrics(prev => ({
        ...prev,
        predictions: prev.predictions + Math.floor(Math.random() * 10),
        latency: Math.max(30, prev.latency + (Math.random() - 0.5) * 5),
      }))
    }, 3000)

    return () => clearInterval(interval)
  }, [])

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
            <Activity className="w-16 h-16 text-yellow-400 mx-auto mb-4" />
            <h1 className="text-5xl font-bold mb-4 gradient-text">
              MLOps Monitoring Dashboard
            </h1>
            <p className="text-xl text-gray-300">
              Production monitoring metrics and data drift detection
            </p>
          </div>

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
            <MetricCard
              title="Total Predictions"
              value={metrics.predictions.toLocaleString()}
              icon={Activity}
              color="from-blue-500 to-cyan-500"
            />
            <MetricCard
              title="Avg Latency"
              value={`${metrics.latency.toFixed(0)}ms`}
              icon={TrendingUp}
              color="from-green-500 to-emerald-500"
            />
            <MetricCard
              title="Error Rate"
              value={`${metrics.errorRate}%`}
              icon={AlertTriangle}
              color="from-red-500 to-orange-500"
            />
            <MetricCard
              title="Drift Score"
              value={metrics.driftScore.toFixed(2)}
              icon={CheckCircle}
              color="from-purple-500 to-pink-500"
            />
          </div>

          {/* Charts */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
              className="glass rounded-xl p-6"
            >
              <h3 className="text-xl font-semibold text-white mb-4">Prediction Volume Over Time</h3>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={predictionVolumeData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                  <XAxis dataKey="day" stroke="#ffffff80" tick={{ fill: '#ffffff80', fontSize: 10 }} />
                  <YAxis stroke="#ffffff80" />
                  <Tooltip 
                    contentStyle={{ 
                      backgroundColor: 'rgba(0,0,0,0.8)', 
                      border: '1px solid rgba(255,255,255,0.2)',
                      borderRadius: '8px',
                      color: '#fff'
                    }}
                  />
                  <Line type="monotone" dataKey="predictions" stroke="#667eea" strokeWidth={2} dot={{ fill: '#667eea', r: 4 }} />
                </LineChart>
              </ResponsiveContainer>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
              className="glass rounded-xl p-6"
            >
              <h3 className="text-xl font-semibold text-white mb-4">Latency Trend</h3>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={latencyData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                  <XAxis dataKey="day" stroke="#ffffff80" tick={{ fill: '#ffffff80', fontSize: 10 }} />
                  <YAxis stroke="#ffffff80" />
                  <Tooltip 
                    contentStyle={{ 
                      backgroundColor: 'rgba(0,0,0,0.8)', 
                      border: '1px solid rgba(255,255,255,0.2)',
                      borderRadius: '8px',
                      color: '#fff'
                    }}
                    formatter={(value: number) => `${value.toFixed(1)}ms`}
                  />
                  <Line type="monotone" dataKey="latency" stroke="#10b981" strokeWidth={2} dot={{ fill: '#10b981', r: 4 }} />
                </LineChart>
              </ResponsiveContainer>
            </motion.div>
          </div>

          {/* Data Drift */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="glass rounded-xl p-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6">Data Drift Detection</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={driftData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                <XAxis dataKey="feature" stroke="#ffffff80" />
                <YAxis stroke="#ffffff80" domain={[0, 0.7]} />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: 'rgba(0,0,0,0.8)', 
                    border: '1px solid rgba(255,255,255,0.2)',
                    borderRadius: '8px',
                    color: '#fff'
                  }}
                />
                <Bar dataKey="score" radius={[8, 8, 0, 0]}>
                  {driftData.map((entry, index) => (
                    <Cell key={index} fill={entry.status === 'warning' ? '#e74c3c' : '#2ecc71'} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
            <div className="mt-6 p-4 bg-blue-500/20 border border-blue-500/50 rounded-lg">
              <p className="text-sm text-gray-300">
                <strong>Drift Threshold:</strong> 0.7 - Scores below 0.3 are normal, 0.3-0.7 require monitoring, above 0.7 trigger retraining.
              </p>
            </div>
          </motion.div>
        </motion.div>
      </div>
    </div>
  )
}



