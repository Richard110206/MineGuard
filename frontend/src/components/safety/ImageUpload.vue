<script setup>
import { ref } from 'vue'
import api from '../../services/api'

const imageFile = ref(null)
const imagePreview = ref(null)
const annotatedImage = ref(null)
const detections = ref([])
const personCount = ref(0)
const analysis = ref(null)
const loading = ref(false)
const analyzing = ref(false)

function onFileChange(e) {
  const file = e.target.files[0]
  if (!file) return
  imageFile.value = file

  const reader = new FileReader()
  reader.onload = (ev) => {
    imagePreview.value = ev.target.result
  }
  reader.readAsDataURL(file)
  resetResults()
}

function resetResults() {
  annotatedImage.value = null
  detections.value = []
  personCount.value = 0
  analysis.value = null
}

async function handleDetect() {
  if (!imageFile.value) return
  loading.value = true
  resetResults()

  const formData = new FormData()
  formData.append('image', imageFile.value)

  try {
    const res = await api.detectImage(formData)
    annotatedImage.value = 'data:image/jpeg;base64,' + res.data.annotated_image
    detections.value = res.data.detections
    personCount.value = res.data.person_count
  } catch (err) {
    console.error('Detection failed:', err)
  } finally {
    loading.value = false
  }
}

async function handleAnalyze() {
  if (!imageFile.value) return
  analyzing.value = true
  resetResults()

  const formData = new FormData()
  formData.append('image', imageFile.value)

  try {
    const res = await api.analyzeImage(formData)
    annotatedImage.value = 'data:image/jpeg;base64,' + res.data.annotated_image
    detections.value = res.data.detections
    personCount.value = res.data.person_count
    analysis.value = res.data.analysis
  } catch (err) {
    console.error('Analysis failed:', err)
    analysis.value = { summary: '分析失败，请稍后重试', error: true }
  } finally {
    analyzing.value = false
  }
}

function onDrop(e) {
  e.preventDefault()
  const file = e.dataTransfer.files[0]
  if (file && file.type.startsWith('image/')) {
    imageFile.value = file
    const reader = new FileReader()
    reader.onload = (ev) => { imagePreview.value = ev.target.result }
    reader.readAsDataURL(file)
    resetResults()
  }
}
</script>

<template>
  <div class="image-upload">
    <div class="upload-header">
      <span class="upload-title">IMAGE ANALYSIS</span>
    </div>

    <!-- Drop zone -->
    <div
      class="drop-zone"
      :class="{ dragging: false, 'has-image': imagePreview }"
      @drop.prevent="onDrop"
      @dragover.prevent
    >
      <template v-if="!imagePreview">
        <div class="drop-icon">
          <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"/>
            <circle cx="8.5" cy="8.5" r="1.5"/>
            <polyline points="21 15 16 10 5 21"/>
          </svg>
        </div>
        <div class="drop-text">Drop image here or click to upload</div>
        <div class="drop-sub">Supports JPG, PNG — for mine safety analysis</div>
      </template>
      <template v-else>
        <img :src="imagePreview" class="preview-img" />
      </template>
      <input type="file" accept="image/*" @change="onFileChange" class="file-input" />
    </div>

    <!-- Action buttons -->
    <div class="actions" v-if="imageFile">
      <button class="btn btn-detect" @click="handleDetect" :disabled="loading">
        {{ loading ? 'Detecting...' : 'YOLO Detect' }}
      </button>
      <button class="btn btn-analyze" @click="handleAnalyze" :disabled="analyzing">
        {{ analyzing ? 'Analyzing...' : 'AI Analyze' }}
      </button>
    </div>

    <!-- Results -->
    <div class="results" v-if="annotatedImage">
      <div class="result-header">
        <span class="result-title">DETECTION RESULT</span>
        <span class="result-count">{{ personCount }} workers detected</span>
      </div>
      <div class="result-image-wrapper">
        <img :src="annotatedImage" class="result-image" />
      </div>
      <div class="detection-list" v-if="detections.length">
        <div v-for="(det, i) in detections" :key="i" class="detection-item">
          <span class="det-class">{{ det.class }}</span>
          <span class="det-conf">{{ (det.confidence * 100).toFixed(1) }}%</span>
        </div>
      </div>
    </div>

    <!-- AI Analysis Report -->
    <div class="analysis-report" v-if="analysis && !analysis.error">
      <div class="analysis-header">
        <span class="analysis-title">AI ANALYSIS REPORT</span>
        <span class="risk-badge" :class="analysis.risk_level || 'low'">{{ analysis.risk_level_cn || analysis.risk_level }}</span>
      </div>
      <div class="analysis-section">
        <div class="section-label">OVERVIEW</div>
        <div class="section-text">{{ analysis.summary }}</div>
      </div>
      <div class="analysis-section" v-if="analysis.person_analysis">
        <div class="section-label">PERSONNEL SAFETY</div>
        <div class="section-text">{{ analysis.person_analysis }}</div>
      </div>
      <div class="analysis-section" v-if="analysis.environment_analysis">
        <div class="section-label">ENVIRONMENT</div>
        <div class="section-text">{{ analysis.environment_analysis }}</div>
      </div>
      <div class="analysis-section" v-if="analysis.suggestions?.length">
        <div class="section-label">SUGGESTIONS</div>
        <ul class="suggestion-list">
          <li v-for="(s, i) in analysis.suggestions" :key="i">{{ s }}</li>
        </ul>
      </div>
    </div>
    <div class="analysis-report error" v-else-if="analysis?.error">
      <div class="section-text">{{ analysis.summary }}</div>
    </div>
  </div>
</template>

<style scoped>
.image-upload {
  background: var(--bg-secondary);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-md);
  padding: 14px;
}

.upload-header {
  margin-bottom: 12px;
}

.upload-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
}

.drop-zone {
  border: 1px dashed var(--border-subtle);
  border-radius: var(--radius-sm);
  padding: 24px;
  text-align: center;
  cursor: pointer;
  position: relative;
  transition: border-color var(--transition-fast);
  overflow: hidden;
}

.drop-zone:hover {
  border-color: var(--cyan-dim);
}

.drop-icon {
  color: var(--text-muted);
  opacity: 0.4;
  margin-bottom: 10px;
}

.drop-text {
  font-size: 11px;
  color: var(--text-secondary);
}

.drop-sub {
  font-size: 9px;
  color: var(--text-muted);
  opacity: 0.6;
  margin-top: 4px;
}

.file-input {
  position: absolute;
  inset: 0;
  opacity: 0;
  cursor: pointer;
}

.preview-img {
  max-width: 100%;
  max-height: 200px;
  border-radius: var(--radius-sm);
  object-fit: contain;
}

.actions {
  display: flex;
  gap: 8px;
  margin-top: 10px;
}

.btn {
  flex: 1;
  padding: 8px;
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 1.5px;
  border: 1px solid;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all var(--transition-fast);
  background: none;
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-detect {
  color: var(--cyan);
  border-color: var(--cyan-dim);
  background: rgba(14, 116, 144, 0.1);
}
.btn-detect:hover:not(:disabled) {
  background: rgba(14, 116, 144, 0.2);
  border-color: var(--cyan);
}

.btn-analyze {
  color: var(--amber);
  border-color: var(--amber-dim);
  background: rgba(245, 158, 11, 0.1);
}
.btn-analyze:hover:not(:disabled) {
  background: rgba(245, 158, 11, 0.2);
  border-color: var(--amber);
}

.results {
  margin-top: 12px;
}

.result-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.result-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
}

.result-count {
  font-size: 10px;
  font-weight: 600;
  color: var(--cyan);
  font-family: var(--font-mono);
}

.result-image-wrapper {
  border-radius: var(--radius-sm);
  overflow: hidden;
  border: 1px solid var(--border-subtle);
}

.result-image {
  width: 100%;
  display: block;
}

.detection-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 8px;
}

.detection-item {
  display: flex;
  gap: 4px;
  padding: 3px 8px;
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  font-size: 9px;
}

.det-class {
  color: var(--text-accent);
  font-weight: 600;
}

.det-conf {
  color: var(--text-muted);
  font-family: var(--font-mono);
}

.analysis-report {
  margin-top: 14px;
  padding: 12px;
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
}

.analysis-report.error {
  border-color: var(--red-dim);
  background: var(--red-glow);
}

.analysis-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.analysis-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
}

.risk-badge {
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 1px;
  padding: 2px 8px;
  border-radius: 3px;
}

.risk-badge.low {
  color: var(--green);
  background: rgba(34, 197, 94, 0.15);
}

.risk-badge.medium {
  color: var(--amber);
  background: rgba(245, 158, 11, 0.15);
}

.risk-badge.high {
  color: var(--red);
  background: rgba(239, 68, 68, 0.15);
}

.analysis-section {
  margin-bottom: 10px;
}

.analysis-section:last-child {
  margin-bottom: 0;
}

.section-label {
  font-size: 8px;
  font-weight: 700;
  letter-spacing: 1.2px;
  color: var(--cyan-dim);
  margin-bottom: 4px;
}

.section-text {
  font-size: 11px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.suggestion-list {
  padding-left: 16px;
  margin: 0;
}

.suggestion-list li {
  font-size: 10px;
  color: var(--text-secondary);
  line-height: 1.6;
}
</style>
