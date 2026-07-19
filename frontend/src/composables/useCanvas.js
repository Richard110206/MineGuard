import { ref } from 'vue'

export function useCanvas() {
  const canvasRef = ref(null)

  const drawFrame = (base64Data) => {
    const canvas = canvasRef.value
    if (!canvas) return

    const img = new Image()
    img.onload = () => {
      canvas.width = img.width
      canvas.height = img.height
      const ctx = canvas.getContext('2d')
      ctx.drawImage(img, 0, 0)
    }
    img.src = 'data:image/jpeg;base64,' + base64Data
  }

  return { canvasRef, drawFrame }
}
