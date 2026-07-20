import { ref } from 'vue'

const COLORS = {
  person: { stroke: '#22c55e', fill: 'rgba(34, 197, 94, 0.15)', label: 'person' },
  default: { stroke: '#3b82f6', fill: 'rgba(59, 130, 246, 0.15)', label: '' },
  violation: { stroke: '#ef4444', fill: 'rgba(239, 68, 68, 0.15)', label: '' },
}

export function useCanvas() {
  const canvasRef = ref(null)

  const drawFrame = (base64Data, detections = [], safetyScore = 100) => {
    const canvas = canvasRef.value
    if (!canvas) return

    const img = new Image()
    img.onload = () => {
      canvas.width = img.width
      canvas.height = img.height
      const ctx = canvas.getContext('2d')

      // Draw raw frame
      ctx.drawImage(img, 0, 0)

      // Draw bounding boxes
      if (detections && detections.length > 0) {
        const scaleX = img.width
        const scaleY = img.height

        for (const det of detections) {
          const isPerson = det.class?.toLowerCase() === 'person'
          const color = COLORS[isPerson ? 'person' : 'default']

          const [x1, y1, x2, y2] = det.bbox || []
          if (x1 == null) continue

          ctx.strokeStyle = color.stroke
          ctx.lineWidth = 2
          ctx.fillStyle = color.fill
          ctx.fillRect(x1, y1, x2 - x1, y2 - y1)
          ctx.strokeRect(x1, y1, x2 - x1, y2 - y1)

          // Draw label
          const label = `${det.class} ${(det.confidence * 100).toFixed(0)}%`
          const fontSize = Math.max(10, Math.min(14, (x2 - x1) / 8))
          ctx.font = `${fontSize}px JetBrains Mono, monospace`

          const textWidth = ctx.measureText(label).width
          const labelY = y1 > fontSize + 4 ? y1 - 4 : y1 + fontSize + 8
          ctx.fillStyle = color.stroke
          ctx.globalAlpha = 0.85
          ctx.fillRect(x1, labelY - fontSize, textWidth + 8, fontSize + 4)
          ctx.globalAlpha = 1.0

          ctx.fillStyle = '#ffffff'
          ctx.fillText(label, x1 + 4, labelY)
        }
      }

      // Draw safety score badge (top-right)
      if (safetyScore != null) {
        const scoreColor = safetyScore >= 80 ? '#22c55e' : safetyScore >= 50 ? '#eab308' : '#ef4444'
        const badgeX = img.width - 10
        const badgeY = 10
        ctx.font = 'bold 16px JetBrains Mono, monospace'
        const scoreText = `${safetyScore}`
        const tw = ctx.measureText(scoreText).width
        const bx = badgeX - tw - 16

        ctx.fillStyle = 'rgba(0,0,0,0.7)'
        ctx.fillRect(bx, badgeY, tw + 16, 26)
        ctx.strokeStyle = scoreColor
        ctx.lineWidth = 1
        ctx.strokeRect(bx, badgeY, tw + 16, 26)

        ctx.fillStyle = scoreColor
        ctx.fillText(scoreText, bx + 8, badgeY + 18)
      }
    }
    img.src = 'data:image/jpeg;base64,' + base64Data
  }

  return { canvasRef, drawFrame }
}
