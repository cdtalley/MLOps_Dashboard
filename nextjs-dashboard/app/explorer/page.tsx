'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { BarChart3, Filter } from 'lucide-react'
import Navigation from '@/components/Navigation'
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line } from 'recharts'

export default function ExplorerPage() {
  const [data, setData] = useState<any[]>([])
  const [filters, setFilters] = useState({
    contract: [] as string[],
    payment: [] as string[],
  })

  // Sample data for charts
  const churnData = [
    { name: 'No Churn', value: 5174, fill: '#2ecc71' },
    { name: 'Churn', value: 1869, fill: '#e74c3c' },
  ]

  const revenueData = [
    { name: 'No Churn', value: 64.40 },
    { name: 'Churn', value: 74.44 },
  ]

  const tenureData = [
    { tenure: '0-12', churn: 45, noChurn: 25 },
    { tenure: '13-24', churn: 30, noChurn: 35 },
    { tenure: '25-36', churn: 20, noChurn: 40 },
    { tenure: '37-48', churn: 15, noChurn: 45 },
    { tenure: '49+', churn: 10, noChurn: 50 },
  ]

  useEffect(() => {
    // Load data - in production, fetch from API
    fetch('/api/data')
      .then(res => res.json())
      .then(data => setData(data))
      .catch(() => {
        // Using sample data
        console.log('Using sample data')
      })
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
            <BarChart3 className="w-16 h-16 text-yellow-400 mx-auto mb-4" />
            <h1 className="text-5xl font-bold mb-4 gradient-text">
              Data Explorer
            </h1>
            <p className="text-xl text-gray-300">
              Interactive visualizations with real-time filtering
            </p>
          </div>

          {/* Filters */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.2 }}
            className="glass rounded-xl p-6 mb-8"
          >
            <div className="flex items-center gap-2 mb-4">
              <Filter className="w-5 h-5 text-white" />
              <h2 className="text-xl font-semibold text-white">Filters</h2>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-300 mb-2">
                  Contract Type
                </label>
                <div className="flex flex-wrap gap-2">
                  {['Month-to-month', 'One year', 'Two year'].map((type) => (
                    <button
                      key={type}
                      onClick={() => {
                        setFilters(prev => ({
                          ...prev,
                          contract: prev.contract.includes(type)
                            ? prev.contract.filter(t => t !== type)
                            : [...prev.contract, type]
                        }))
                      }}
                      className={`px-4 py-2 rounded-lg transition-colors ${
                        filters.contract.includes(type)
                          ? 'bg-gradient-primary text-white'
                          : 'bg-white/10 text-gray-300 hover:bg-white/20'
                      }`}
                    >
                      {type}
                    </button>
                  ))}
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-300 mb-2">
                  Payment Method
                </label>
                <div className="flex flex-wrap gap-2">
                  {['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'].map((method) => (
                    <button
                      key={method}
                      onClick={() => {
                        setFilters(prev => ({
                          ...prev,
                          payment: prev.payment.includes(method)
                            ? prev.payment.filter(m => m !== method)
                            : [...prev.payment, method]
                        }))
                      }}
                      className={`px-4 py-2 rounded-lg text-sm transition-colors ${
                        filters.payment.includes(method)
                          ? 'bg-gradient-primary text-white'
                          : 'bg-white/10 text-gray-300 hover:bg-white/20'
                      }`}
                    >
                      {method}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </motion.div>

          {/* Charts */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
              className="glass rounded-xl p-6"
            >
              <h3 className="text-xl font-semibold text-white mb-4">Churn Distribution</h3>
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie
                    data={churnData}
                    cx="50%"
                    cy="50%"
                    labelLine={false}
                    label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                    outerRadius={100}
                    fill="#8884d8"
                    dataKey="value"
                  >
                    {churnData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.fill} />
                    ))}
                  </Pie>
                  <Tooltip />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.4 }}
              className="glass rounded-xl p-6"
            >
              <h3 className="text-xl font-semibold text-white mb-4">Revenue Analysis</h3>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={revenueData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                  <XAxis dataKey="name" stroke="#ffffff80" />
                  <YAxis stroke="#ffffff80" />
                  <Tooltip 
                    contentStyle={{ 
                      backgroundColor: 'rgba(0,0,0,0.8)', 
                      border: '1px solid rgba(255,255,255,0.2)',
                      borderRadius: '8px',
                      color: '#fff'
                    }}
                  />
                  <Bar dataKey="value" fill="#667eea" radius={[8, 8, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </motion.div>
          </div>

          {/* Tenure Analysis Chart */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
            className="glass rounded-xl p-6"
          >
            <h3 className="text-xl font-semibold text-white mb-4">Tenure Distribution by Churn</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={tenureData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#ffffff20" />
                <XAxis dataKey="tenure" stroke="#ffffff80" />
                <YAxis stroke="#ffffff80" />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: 'rgba(0,0,0,0.8)', 
                    border: '1px solid rgba(255,255,255,0.2)',
                    borderRadius: '8px',
                    color: '#fff'
                  }}
                />
                <Legend />
                <Bar dataKey="noChurn" stackId="a" fill="#2ecc71" name="No Churn" />
                <Bar dataKey="churn" stackId="a" fill="#e74c3c" name="Churn" />
              </BarChart>
            </ResponsiveContainer>
          </motion.div>
        </motion.div>
      </div>
    </div>
  )
}



