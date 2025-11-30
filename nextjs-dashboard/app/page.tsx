'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { 
  TrendingUp, 
  Brain, 
  BarChart3, 
  Zap, 
  Shield, 
  Activity,
  ArrowRight,
  Sparkles
} from 'lucide-react'
import Link from 'next/link'
import MetricCard from '@/components/MetricCard'
import Navigation from '@/components/Navigation'

export default function Home() {
  const [metrics, setMetrics] = useState({
    accuracy: 0,
    auc: 0,
    f1: 0,
    predictions: 0,
  })

  useEffect(() => {
    // Simulate loading metrics
    setTimeout(() => {
      setMetrics({
        accuracy: 0.81,
        auc: 0.847,
        f1: 0.62,
        predictions: 12543,
      })
    }, 500)
  }, [])

  const features = [
    {
      icon: BarChart3,
      title: 'Data Explorer',
      description: 'Interactive visualizations with real-time filtering',
      color: 'from-blue-500 to-cyan-500',
      href: '/explorer',
    },
    {
      icon: Brain,
      title: 'Model Predictor',
      description: 'Real-time churn predictions with probability scores',
      color: 'from-purple-500 to-pink-500',
      href: '/predictor',
    },
    {
      icon: TrendingUp,
      title: 'Model Performance',
      description: 'Comprehensive metrics and evaluation results',
      color: 'from-green-500 to-emerald-500',
      href: '/performance',
    },
    {
      icon: Zap,
      title: 'Feature Analysis',
      description: 'Understanding feature importance and correlations',
      color: 'from-orange-500 to-red-500',
      href: '/features',
    },
    {
      icon: Activity,
      title: 'MLOps Monitoring',
      description: 'Production monitoring and data drift detection',
      color: 'from-indigo-500 to-purple-500',
      href: '/monitoring',
    },
    {
      icon: Shield,
      title: 'Production Ready',
      description: 'Deployment artifacts and model versioning',
      color: 'from-teal-500 to-blue-500',
      href: '/deployment',
    },
  ]

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900">
      <Navigation />
      
      <div className="container mx-auto px-4 py-16">
        {/* Hero Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="text-center mb-16"
        >
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: 'spring' }}
            className="inline-block mb-6"
          >
            <Sparkles className="w-16 h-16 text-yellow-400" />
          </motion.div>
          
          <h1 className="text-6xl md:text-7xl font-bold mb-6 gradient-text">
            MLOps Showcase
          </h1>
          <p className="text-xl md:text-2xl text-gray-300 mb-8 max-w-3xl mx-auto">
            End-to-End Machine Learning Operations Pipeline
            <br />
            <span className="text-lg text-gray-400">From Raw Data to Production Insights</span>
          </p>
          
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.4 }}
            className="flex gap-4 justify-center flex-wrap"
          >
            <Link href="/explorer">
              <motion.button
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                className="px-8 py-4 bg-gradient-primary text-white rounded-lg font-semibold text-lg shadow-lg hover:shadow-xl transition-shadow flex items-center gap-2"
              >
                Explore Dashboard
                <ArrowRight className="w-5 h-5" />
              </motion.button>
            </Link>
            <Link href="/predictor">
              <motion.button
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                className="px-8 py-4 bg-white/10 backdrop-blur-lg text-white rounded-lg font-semibold text-lg border border-white/20 hover:bg-white/20 transition-colors"
              >
                Try Predictions
              </motion.button>
            </Link>
          </motion.div>
        </motion.div>

        {/* Metrics Cards */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-16"
        >
          <MetricCard
            title="Model Accuracy"
            value={`${(metrics.accuracy * 100).toFixed(1)}%`}
            icon={TrendingUp}
            color="from-green-500 to-emerald-500"
            delay={0.1}
          />
          <MetricCard
            title="AUC Score"
            value={metrics.auc.toFixed(3)}
            icon={Brain}
            color="from-blue-500 to-cyan-500"
            delay={0.2}
          />
          <MetricCard
            title="F1 Score"
            value={metrics.f1.toFixed(2)}
            icon={BarChart3}
            color="from-purple-500 to-pink-500"
            delay={0.3}
          />
          <MetricCard
            title="Predictions"
            value={metrics.predictions.toLocaleString()}
            icon={Activity}
            color="from-orange-500 to-red-500"
            delay={0.4}
          />
        </motion.div>

        {/* Features Grid */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5 }}
        >
          <h2 className="text-4xl font-bold text-center mb-12 gradient-text">
            Dashboard Features
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {features.map((feature, index) => (
              <Link key={feature.title} href={feature.href}>
                <motion.div
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: 0.6 + index * 0.1 }}
                  whileHover={{ scale: 1.05, y: -5 }}
                  className="glass rounded-xl p-6 cursor-pointer group"
                >
                  <div className={`w-12 h-12 rounded-lg bg-gradient-to-br ${feature.color} p-3 mb-4 group-hover:scale-110 transition-transform`}>
                    <feature.icon className="w-full h-full text-white" />
                  </div>
                  <h3 className="text-xl font-semibold mb-2 text-white">
                    {feature.title}
                  </h3>
                  <p className="text-gray-300 text-sm">
                    {feature.description}
                  </p>
                  <ArrowRight className="w-5 h-5 text-gray-400 mt-4 group-hover:translate-x-2 transition-transform" />
                </motion.div>
              </Link>
            ))}
          </div>
        </motion.div>

        {/* Tech Stack */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1 }}
          className="mt-16 text-center"
        >
          <h3 className="text-2xl font-semibold mb-6 text-white">
            Built With Modern Technology
          </h3>
          <div className="flex flex-wrap justify-center gap-4">
            {['Next.js', 'React', 'TypeScript', 'Tailwind CSS', 'Framer Motion', 'Plotly', 'Python', 'MLflow'].map((tech) => (
              <motion.span
                key={tech}
                whileHover={{ scale: 1.1 }}
                className="px-4 py-2 bg-white/10 backdrop-blur-lg rounded-full text-sm text-white border border-white/20"
              >
                {tech}
              </motion.span>
            ))}
          </div>
        </motion.div>
      </div>
    </div>
  )
}



