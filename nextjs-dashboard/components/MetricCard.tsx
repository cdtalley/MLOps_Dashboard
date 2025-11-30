'use client'

import { motion } from 'framer-motion'
import { LucideIcon } from 'lucide-react'

interface MetricCardProps {
  title: string
  value: string | number
  icon: LucideIcon
  color: string
  delay?: number
}

export default function MetricCard({ title, value, icon: Icon, color, delay = 0 }: MetricCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay }}
      whileHover={{ scale: 1.05, y: -5 }}
      className="glass rounded-xl p-6 cursor-pointer"
    >
      <div className={`w-12 h-12 rounded-lg bg-gradient-to-br ${color} p-3 mb-4`}>
        <Icon className="w-full h-full text-white" />
      </div>
      <h3 className="text-sm text-gray-300 mb-2">{title}</h3>
      <p className="text-3xl font-bold text-white">{value}</p>
    </motion.div>
  )
}



