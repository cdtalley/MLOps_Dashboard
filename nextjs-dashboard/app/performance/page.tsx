'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { TrendingUp, Award, Target, Zap } from 'lucide-react'
import Navigation from '@/components/Navigation'
import MetricCard from '@/components/MetricCard'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar } from 'recharts'

export default function PerformancePage() {
  const [metrics, setMetrics] = useState({
    accuracy: 0.81,
    precision: 0.75,
    recall: 0.52,
    f1: 0.62,
    auc: 0.847,
  })

  const radarData = [
    { subject: 'Accuracy', A: metrics.accuracy * 100, fullMark: 100 },
    { subject: 'Precision', A: metrics.precision * 100, fullMark: 100 },
    { subject: 'Recall', A: metrics.recall * 100, fullMark: 100 },
    { subject: 'F1 Score', A: metrics.f1 * 100, fullMark: 100 },
    { subject: 'AUC', A: metrics.auc * 100, fullMark: 100 },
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
            <TrendingUp className="w-16 h-16 text-yellow-400 mx-auto mb-4" />
            <h1 className="text-5xl font-bold mb-4 gradient-text">
              Model Performance
            </h1>
            <p className="text-xl text-gray-300">
              Comprehensive metrics and evaluation results
            </p>
          </div>

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6 mb-12">
            <MetricCard
              title="Accuracy"
              value={`${(metrics.accuracy * 100).toFixed(1)}%`}
              icon={Target}
              color="from-green-500 to-emerald-500"
            />
            <MetricCard
              title="Precision"
              value={`${(metrics.precision * 100).toFixed(1)}%`}
              icon={Award}
              color="from-blue-500 to-cyan-500"
            />
            <MetricCard
              title="Recall"
              value={`${(metrics.recall * 100).toFixed(1)}%`}
              icon={Zap}
              color="from-purple-500 to-pink-500"
            />
            <MetricCard
              title="F1 Score"
              value={metrics.f1.toFixed(2)}
              icon={TrendingUp}
              color="from-orange-500 to-red-500"
            />
            <MetricCard
              title="AUC"
              value={metrics.auc.toFixed(3)}
              icon={Award}
              color="from-indigo-500 to-purple-500"
            />
          </div>

          {/* Performance Chart */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="glass rounded-xl p-8 mb-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6">Performance Metrics Comparison</h2>
            <ResponsiveContainer width="100%" height={400}>
              <BarChart data={[
                { metric: 'Accuracy', value: metrics.accuracy * 100 },
                { metric: 'Precision', value: metrics.precision * 100 },
                { metric: 'Recall', value: metrics.recall * 100 },
                { metric: 'F1 Score', value: metrics.f1 * 100 },
                { metric: 'AUC', value: metrics.auc * 100 },
              ]}>
                <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                <XAxis dataKey="metric" stroke="#ffffff80" />
                <YAxis stroke="#ffffff80" domain={[0, 100]} />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: 'rgba(0,0,0,0.8)', 
                    border: '1px solid rgba(255,255,255,0.2)',
                    borderRadius: '8px',
                    color: '#fff'
                  }}
                  formatter={(value: number) => `${value.toFixed(1)}%`}
                />
                <Bar dataKey="value" fill="#667eea" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </motion.div>

          {/* Model Info */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="glass rounded-xl p-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6">Model Information</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <h3 className="text-lg font-semibold text-gray-300 mb-4">Training Details</h3>
                <div className="space-y-2 text-gray-400">
                  <p>Model Type: Random Forest</p>
                  <p>Training Samples: 5,636</p>
                  <p>Test Samples: 1,409</p>
                  <p>Features: 45</p>
                </div>
              </div>
              <div>
                <h3 className="text-lg font-semibold text-gray-300 mb-4">Performance Summary</h3>
                <div className="space-y-2 text-gray-400">
                  <p>Best Model: Random Forest</p>
                  <p>Training Date: {new Date().toLocaleDateString()}</p>
                  <p>MLflow Experiment: Active</p>
                  <p>Status: Production Ready</p>
                </div>
              </div>
            </div>
          </motion.div>

          {/* Radar Chart */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
            className="glass rounded-xl p-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6">Performance Radar Chart</h2>
            <ResponsiveContainer width="100%" height={400}>
              <RadarChart data={radarData}>
                <PolarGrid stroke="#ffffff20" />
                <PolarAngleAxis dataKey="subject" stroke="#ffffff80" />
                <PolarRadiusAxis angle={90} domain={[0, 100]} stroke="#ffffff80" />
                <Radar
                  name="Model Performance"
                  dataKey="A"
                  stroke="#667eea"
                  fill="#667eea"
                  fillOpacity={0.6}
                />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: 'rgba(0,0,0,0.8)', 
                    border: '1px solid rgba(255,255,255,0.2)',
                    borderRadius: '8px',
                    color: '#fff'
                  }}
                  formatter={(value: number) => `${value.toFixed(1)}%`}
                />
              </RadarChart>
            </ResponsiveContainer>
          </motion.div>
        </motion.div>
      </div>
    </div>
  )
}



