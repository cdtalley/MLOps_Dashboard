'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Shield, Package, GitBranch, Server, CheckCircle, Clock, AlertCircle } from 'lucide-react'
import Navigation from '@/components/Navigation'

export default function DeploymentPage() {
  const [selectedVersion, setSelectedVersion] = useState('v2.1.0')

  const deployments = [
    {
      version: 'v2.1.0',
      status: 'active',
      date: '2024-01-15',
      model: 'XGBoost',
      accuracy: '81.2%',
      environment: 'Production',
      instances: 3,
    },
    {
      version: 'v2.0.5',
      status: 'rollback',
      date: '2024-01-10',
      model: 'LightGBM',
      accuracy: '79.8%',
      environment: 'Staging',
      instances: 1,
    },
    {
      version: 'v1.9.2',
      status: 'archived',
      date: '2024-01-01',
      model: 'Random Forest',
      accuracy: '78.5%',
      environment: 'Production',
      instances: 0,
    },
  ]

  const artifacts = [
    { name: 'model.pkl', size: '2.4 MB', type: 'Model' },
    { name: 'preprocessor.pkl', size: '156 KB', type: 'Preprocessor' },
    { name: 'requirements.txt', size: '1.2 KB', type: 'Dependencies' },
    { name: 'config.yaml', size: '0.8 KB', type: 'Configuration' },
    { name: 'metadata.json', size: '0.5 KB', type: 'Metadata' },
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
          <h1 className="text-4xl md:text-5xl font-bold mb-4 gradient-text">
            Deployment & Versioning
          </h1>
          <p className="text-xl text-gray-300 mb-12">
            Production-ready model artifacts and deployment management
          </p>

          {/* Current Deployment */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="glass rounded-xl p-6 mb-8"
          >
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center gap-3">
                <Server className="w-8 h-8 text-blue-400" />
                <h2 className="text-2xl font-semibold text-white">Current Production Deployment</h2>
              </div>
              <span className="px-4 py-2 bg-green-500/20 text-green-400 rounded-lg border border-green-500/30 flex items-center gap-2">
                <CheckCircle className="w-4 h-4" />
                Active
              </span>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div>
                <p className="text-gray-400 text-sm mb-1">Version</p>
                <p className="text-2xl font-bold text-white">{selectedVersion}</p>
              </div>
              <div>
                <p className="text-gray-400 text-sm mb-1">Model</p>
                <p className="text-xl font-semibold text-white">XGBoost Classifier</p>
              </div>
              <div>
                <p className="text-gray-400 text-sm mb-1">Accuracy</p>
                <p className="text-2xl font-bold text-green-400">81.2%</p>
              </div>
            </div>
          </motion.div>

          {/* Deployment History */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="glass rounded-xl p-6 mb-8"
          >
            <h2 className="text-2xl font-semibold text-white mb-6 flex items-center gap-3">
              <GitBranch className="w-6 h-6 text-purple-400" />
              Deployment History
            </h2>
            
            <div className="space-y-4">
              {deployments.map((deployment, index) => (
                <motion.div
                  key={deployment.version}
                  initial={{ opacity: 0, x: -20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.3 + index * 0.1 }}
                  className={`p-4 rounded-lg border ${
                    deployment.status === 'active'
                      ? 'bg-green-500/10 border-green-500/30'
                      : deployment.status === 'rollback'
                      ? 'bg-yellow-500/10 border-yellow-500/30'
                      : 'bg-gray-500/10 border-gray-500/30'
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-4">
                      <div>
                        <p className="text-lg font-semibold text-white">{deployment.version}</p>
                        <p className="text-sm text-gray-400">{deployment.date}</p>
                      </div>
                      <div className="h-12 w-px bg-gray-600" />
                      <div>
                        <p className="text-sm text-gray-400">Model</p>
                        <p className="text-white font-medium">{deployment.model}</p>
                      </div>
                      <div className="h-12 w-px bg-gray-600" />
                      <div>
                        <p className="text-sm text-gray-400">Accuracy</p>
                        <p className="text-white font-medium">{deployment.accuracy}</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-3">
                      <span className={`px-3 py-1 rounded text-sm ${
                        deployment.status === 'active'
                          ? 'bg-green-500/20 text-green-400'
                          : deployment.status === 'rollback'
                          ? 'bg-yellow-500/20 text-yellow-400'
                          : 'bg-gray-500/20 text-gray-400'
                      }`}>
                        {deployment.status}
                      </span>
                    </div>
                  </div>
                </motion.div>
              ))}
            </div>
          </motion.div>

          {/* Artifacts */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="glass rounded-xl p-6"
          >
            <h2 className="text-2xl font-semibold text-white mb-6 flex items-center gap-3">
              <Package className="w-6 h-6 text-orange-400" />
              Deployment Artifacts
            </h2>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {artifacts.map((artifact, index) => (
                <motion.div
                  key={artifact.name}
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ delay: 0.5 + index * 0.05 }}
                  className="p-4 bg-white/5 rounded-lg border border-white/10 hover:bg-white/10 transition-colors"
                >
                  <div className="flex items-center justify-between mb-2">
                    <p className="text-white font-medium">{artifact.name}</p>
                    <Shield className="w-4 h-4 text-gray-400" />
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-xs text-gray-400">{artifact.type}</span>
                    <span className="text-xs text-gray-500">{artifact.size}</span>
                  </div>
                </motion.div>
              ))}
            </div>
          </motion.div>
        </motion.div>
      </div>
    </div>
  )
}

