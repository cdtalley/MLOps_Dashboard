import { NextRequest, NextResponse } from 'next/server'

export async function POST(request: NextRequest) {
  try {
    const body = await request.json()
    
    // For demo purposes, return simulated prediction
    // In production, this would call the Python script
    
    // Simulate prediction based on input
    const tenure = body.tenure || 12
    const monthlyCharges = body.MonthlyCharges || 50
    const contract = body.Contract || 'Month-to-month'
    
    // Simple prediction logic (demo)
    let probability = 0.3 // Base probability
    
    if (contract === 'Month-to-month') probability += 0.3
    if (tenure < 12) probability += 0.2
    if (monthlyCharges > 70) probability += 0.1
    
    probability = Math.min(probability, 0.95) // Cap at 95%
    const prediction = probability > 0.5 ? 1 : 0
    
    return NextResponse.json({
      prediction,
      probability,
      confidence: Math.max(probability, 1 - probability),
      success: true
    })
  } catch (error: any) {
    console.error('Prediction error:', error)
    return NextResponse.json(
      { 
        error: error.message || 'Prediction failed',
        prediction: 0,
        probability: 0.5,
        confidence: 0.5,
        success: false
      },
      { status: 500 }
    )
  }
}



