import streamlit as st

st.set_page_config(
    page_title="💖 For Cilla – With Love",
    page_icon="💖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, header, footer, .stDeployButton {display: none !important;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: none !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_APP = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>For Cilla 💖</title>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,1,0" rel="stylesheet"/>

<script src="https://cdn.jsdelivr.net/npm/@mediapipe/hands/hands.js" crossorigin="anonymous"></script>
<script src="https://cdn.jsdelivr.net/npm/@mediapipe/camera_utils/camera_utils.js" crossorigin="anonymous"></script>

<script type="importmap">
{
  "imports": {
    "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
    "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
  }
}
</script>

<style>
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  font-family: 'Inter', sans-serif;
  background: #08080e;
  color: #e0e0e0;
  overflow: hidden;
  width: 100vw; height: 100vh;
}
#canvas-container {
  position: fixed; inset: 0; z-index: 0;
  background: radial-gradient(ellipse at center, #12101f 0%, #08080e 70%);
}

/* ── UI Panel ── */
#ui-panel {
  position: fixed; top: 20px; left: 20px; z-index: 100;
  width: 270px;
  background: rgba(15, 15, 25, 0.65);
  backdrop-filter: blur(24px) saturate(1.4);
  -webkit-backdrop-filter: blur(24px) saturate(1.4);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 20px;
  padding: 22px 18px;
  display: flex; flex-direction: column; gap: 16px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.45);
  transition: transform 0.4s cubic-bezier(.4,0,.2,1), opacity 0.4s;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
}
#ui-panel::-webkit-scrollbar { width: 4px; }
#ui-panel::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.15); border-radius: 4px; }
#ui-panel.hidden { transform: translateX(-310px); opacity: 0; pointer-events: none; }

.panel-title {
  font-size: 15px; font-weight: 700; letter-spacing: 0.5px;
  background: linear-gradient(135deg, #ff6b9d, #c084fc, #60a5fa);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  background-clip: text; text-transform: uppercase;
}
.section-label {
  font-size: 11px; font-weight: 600; text-transform: uppercase;
  letter-spacing: 1.2px; color: rgba(255,255,255,0.4); margin-bottom: 8px;
}

/* Pattern grid (manual select when no camera) */
.pattern-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }
.pattern-btn {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 12px; padding: 8px 2px;
  cursor: pointer; transition: all 0.25s;
  display: flex; flex-direction: column; align-items: center; gap: 3px;
  color: rgba(255,255,255,0.65);
}
.pattern-btn:hover {
  background: rgba(255,255,255,0.09);
  border-color: rgba(255,255,255,0.15);
  transform: translateY(-2px);
}
.pattern-btn.active {
  background: rgba(192,132,252,0.15);
  border-color: rgba(192,132,252,0.4);
  color: #c084fc;
  box-shadow: 0 0 16px rgba(192,132,252,0.15);
}
.pattern-btn .icon { font-size: 20px; }
.pattern-btn .label { font-size: 8px; font-weight: 600; letter-spacing: 0.4px; text-transform: uppercase; }

.color-row { display: flex; align-items: center; gap: 12px; }
.color-input-wrap {
  position: relative; width: 36px; height: 36px; border-radius: 10px;
  overflow: hidden; border: 2px solid rgba(255,255,255,0.1); flex-shrink: 0;
}
.color-input-wrap input[type="color"] {
  position: absolute; inset: -8px; width: calc(100% + 16px); height: calc(100% + 16px);
  border: none; cursor: pointer; background: none;
}
.color-hex { font-size: 13px; font-weight: 500; color: rgba(255,255,255,0.5); }

.action-btn {
  display: flex; align-items: center; gap: 10px;
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 12px; padding: 10px 14px;
  cursor: pointer; color: rgba(255,255,255,0.7);
  font-size: 13px; font-weight: 500; font-family: 'Inter', sans-serif;
  transition: all 0.25s; width: 100%;
}
.action-btn:hover { background: rgba(255,255,255,0.09); border-color: rgba(255,255,255,0.15); }
.action-btn.active-cam {
  background: rgba(96,165,250,0.12);
  border-color: rgba(96,165,250,0.35); color: #60a5fa;
}
.action-btn .material-symbols-outlined { font-size: 20px; }

#toggle-panel {
  position: fixed; top: 24px; left: 24px; z-index: 99;
  width: 42px; height: 42px;
  background: rgba(15,15,25,0.7); backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.08); border-radius: 12px;
  display: none; align-items: center; justify-content: center;
  cursor: pointer; color: rgba(255,255,255,0.7); transition: all 0.25s;
}
#toggle-panel:hover { background: rgba(255,255,255,0.1); }
#ui-panel.hidden ~ #toggle-panel { display: flex; }

/* Webcam PiP */
#webcam-container {
  position: fixed; bottom: 20px; right: 20px; z-index: 100;
  width: 220px; height: 170px; border-radius: 16px; overflow: hidden;
  border: 2px solid rgba(255,255,255,0.1);
  box-shadow: 0 8px 32px rgba(0,0,0,0.5);
  display: none; background: #000;
}
#webcam-container.visible { display: block; }
#webcam-video { width: 100%; height: 100%; object-fit: cover; transform: scaleX(-1); }
#webcam-label {
  position: absolute; top: 8px; left: 10px;
  font-size: 10px; font-weight: 600; text-transform: uppercase;
  letter-spacing: 1px; color: rgba(255,255,255,0.6);
  background: rgba(0,0,0,0.5); padding: 3px 8px; border-radius: 6px;
}
#gesture-status {
  position: absolute; bottom: 8px; left: 8px; right: 8px;
  font-size: 11px; font-weight: 600;
  color: #c084fc;
  background: rgba(0,0,0,0.6); padding: 5px 10px; border-radius: 8px;
  text-align: center; letter-spacing: 0.3px;
  transition: all 0.3s;
}

#info-toast {
  position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); z-index: 200;
  background: rgba(15,15,25,0.8); backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.08); border-radius: 12px;
  padding: 12px 24px; font-size: 13px; color: rgba(255,255,255,0.7);
  opacity: 0; transition: opacity 0.5s; pointer-events: none;
  white-space: nowrap;
}
#info-toast.show { opacity: 1; }
#particle-info {
  position: fixed; top: 24px; right: 24px; z-index: 100;
  font-size: 11px; font-weight: 500; color: rgba(255,255,255,0.3); letter-spacing: 0.5px;
}

/* Loading */
#loading-overlay {
  position: fixed; inset: 0; z-index: 9999; background: #08080e;
  display: flex; align-items: center; justify-content: center;
  flex-direction: column; gap: 16px; transition: opacity 0.6s;
}
#loading-overlay.fade-out { opacity: 0; pointer-events: none; }
.loader { width: 40px; height: 40px; border: 3px solid rgba(192,132,252,0.15); border-top-color: #c084fc; border-radius: 50%; animation: spin 0.8s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }
.loader-text { font-size: 13px; color: rgba(255,255,255,0.5); letter-spacing: 0.5px; }

/* ── Tutorial / Gesture Guide (inline in panel) ── */
.gesture-guide {
  display: flex; flex-direction: column; gap: 6px;
}
.gesture-row {
  display: flex; align-items: center; gap: 10px;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.04);
  border-radius: 10px;
  padding: 8px 10px;
  transition: all 0.3s;
}
.gesture-row.highlight {
  background: rgba(192,132,252,0.1);
  border-color: rgba(192,132,252,0.3);
}
.gesture-emoji { font-size: 22px; flex-shrink: 0; width: 30px; text-align: center; }
.gesture-detail { flex: 1; }
.gesture-detail .g-name { font-size: 11px; font-weight: 600; color: rgba(255,255,255,0.75); }
.gesture-detail .g-desc { font-size: 10px; color: rgba(255,255,255,0.4); }

/* Hidden canvas for text */
#text-canvas { display: none; }
</style>
</head>
<body>

<div id="loading-overlay">
  <div class="loader"></div>
  <div class="loader-text">Preparing something special for you, Cilla… 💖</div>
</div>

<div id="canvas-container"></div>

<!-- ── UI Panel ── -->
<div id="ui-panel">
  <div class="panel-title">💖 For Cilla</div>

  <div style="display:flex;flex-direction:column;gap:8px;">
    <button class="action-btn" id="btn-camera">
      <span class="material-symbols-outlined">videocam</span>
      <span>Enable Gesture</span>
    </button>
    <button class="action-btn" id="btn-fullscreen">
      <span class="material-symbols-outlined">fullscreen</span>
      <span>Fullscreen</span>
    </button>
    <button class="action-btn" id="btn-hide-panel">
      <span class="material-symbols-outlined">visibility_off</span>
      <span>Hide Panel</span>
    </button>
  </div>

  <!-- Manual pattern select (always available) -->
  <div>
    <div class="section-label">Pattern (tap to select)</div>
    <div class="pattern-grid" id="pattern-grid">
      <button class="pattern-btn active" data-pattern="heart" title="Heart">
        <span class="icon">💖</span><span class="label">Heart</span>
      </button>
      <button class="pattern-btn" data-pattern="iloveu" title="I Love U">
        <span class="icon">💌</span><span class="label">I Love U</span>
      </button>
      <button class="pattern-btn" data-pattern="cilla" title="Cilla">
        <span class="icon">✨</span><span class="label">Cilla</span>
      </button>
      <button class="pattern-btn" data-pattern="rose" title="Rose">
        <span class="icon">🌹</span><span class="label">Rose</span>
      </button>
      <button class="pattern-btn" data-pattern="lips" title="Kiss">
        <span class="icon">💋</span><span class="label">Kiss</span>
      </button>
      <button class="pattern-btn" data-pattern="butterfly" title="Butterfly">
        <span class="icon">🦋</span><span class="label">Butterfly</span>
      </button>
      <button class="pattern-btn" data-pattern="arrow" title="Cupid Arrow">
        <span class="icon">🏹</span><span class="label">Cupid</span>
      </button>
      <button class="pattern-btn" data-pattern="diamond" title="Diamond">
        <span class="icon">💎</span><span class="label">Diamond</span>
      </button>
      <button class="pattern-btn" data-pattern="galaxy" title="Galaxy">
        <span class="icon">⭐</span><span class="label">Galaxy</span>
      </button>
    </div>
  </div>

  <!-- Gesture guide -->
  <div>
    <div class="section-label">Gesture Control (with camera)</div>
    <div class="gesture-guide" id="gesture-guide">
      <div class="section-label" style="margin-bottom:4px;margin-top:0;font-size:10px;color:rgba(255,255,255,0.3)">Thumb down</div>
      <div class="gesture-row" id="g-0-0">
        <div class="gesture-emoji">✊</div>
        <div class="gesture-detail">
          <div class="g-name">Fist → 💖 Heart</div>
          <div class="g-desc">All fingers closed</div>
        </div>
      </div>
      <div class="gesture-row" id="g-0-1">
        <div class="gesture-emoji">☝️</div>
        <div class="gesture-detail">
          <div class="g-name">1 Finger → 💌 I Love U</div>
          <div class="g-desc">Index finger only</div>
        </div>
      </div>
      <div class="gesture-row" id="g-0-2">
        <div class="gesture-emoji">✌️</div>
        <div class="gesture-detail">
          <div class="g-name">2 Fingers → ✨ Cilla</div>
          <div class="g-desc">Peace sign</div>
        </div>
      </div>
      <div class="gesture-row" id="g-0-3">
        <div class="gesture-emoji">🤟</div>
        <div class="gesture-detail">
          <div class="g-name">3 Fingers → 🌹 Rose</div>
          <div class="g-desc">Three fingers up</div>
        </div>
      </div>
      <div class="gesture-row" id="g-0-4">
        <div class="gesture-emoji">🖖</div>
        <div class="gesture-detail">
          <div class="g-name">4 Fingers → 🦋 Butterfly</div>
          <div class="g-desc">Four fingers (no thumb)</div>
        </div>
      </div>
      <div class="section-label" style="margin-bottom:4px;margin-top:8px;font-size:10px;color:rgba(255,255,255,0.3)">Thumb up +</div>
      <div class="gesture-row" id="g-1-0">
        <div class="gesture-emoji">👍</div>
        <div class="gesture-detail">
          <div class="g-name">Thumb Only → 💋 Kiss</div>
          <div class="g-desc">Only thumb extended</div>
        </div>
      </div>
      <div class="gesture-row" id="g-1-1">
        <div class="gesture-emoji">👆</div>
        <div class="gesture-detail">
          <div class="g-name">Thumb + 1 → 💎 Diamond</div>
          <div class="g-desc">Thumb + index finger</div>
        </div>
      </div>
      <div class="gesture-row" id="g-1-2">
        <div class="gesture-emoji">🤞</div>
        <div class="gesture-detail">
          <div class="g-name">Thumb + 2 → 🏹 Cupid</div>
          <div class="g-desc">Thumb + two fingers</div>
        </div>
      </div>
      <div class="gesture-row" id="g-1-3">
        <div class="gesture-emoji">🤟</div>
        <div class="gesture-detail">
          <div class="g-name">Thumb + 3 → ⭐ Galaxy</div>
          <div class="g-desc">Thumb + three fingers</div>
        </div>
      </div>
      <div class="gesture-row" id="g-1-4">
        <div class="gesture-emoji">🖐️</div>
        <div class="gesture-detail">
          <div class="g-name">Open Hand → ✨ Disperse</div>
          <div class="g-desc">All five fingers open</div>
        </div>
      </div>
    </div>
  </div>

  <div>
    <div class="section-label">Color</div>
    <div class="color-row">
      <div class="color-input-wrap">
        <input type="color" id="color-picker" value="#ff6b9d"/>
      </div>
      <span class="color-hex" id="color-hex">#ff6b9d</span>
    </div>
  </div>


</div>

<button id="toggle-panel" title="Show Panel">
  <span class="material-symbols-outlined">menu</span>
</button>

<div id="webcam-container">
  <video id="webcam-video" autoplay playsinline muted></video>
  <div id="webcam-label">CAMERA</div>
  <div id="gesture-status">Waiting for hand…</div>
</div>

<div id="particle-info"></div>
<div id="info-toast"></div>
<canvas id="text-canvas"></canvas>

<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';

const PARTICLE_COUNT = 7000;
const MORPH_SPEED = 0.03;
const DISPERSION_RADIUS = 14;

let gestureOpenness = 0;
let targetOpenness = 0;
let currentPattern = 'heart';
let pendingGesturePattern = null;
let currentColor = new THREE.Color('#ff6b9d');
let targetColor = new THREE.Color('#ff6b9d');
let cameraEnabled = false;
let mpHands = null;
let mpCamera = null;
let detectedFingers = -1;

// ── Gesture mapping: [thumbUp][otherFingerCount] ──
// Group A: thumb DOWN + 0–4 other fingers
// Group B: thumb UP + 0–4 other fingers
const GESTURE_TABLE = {
  // thumb down
  '0-0': { pattern: 'heart',     label: '✊ Fist → Heart' },
  '0-1': { pattern: 'iloveu',    label: '☝️ 1 Finger → I Love U' },
  '0-2': { pattern: 'cilla',     label: '✌️ 2 Fingers → Cilla' },
  '0-3': { pattern: 'rose',      label: '🤟 3 Fingers → Rose' },
  '0-4': { pattern: 'butterfly', label: '🖖 4 Fingers → Butterfly' },
  // thumb up
  '1-0': { pattern: 'lips',      label: '👍 Thumb → Kiss' },
  '1-1': { pattern: 'diamond',   label: '👆 Thumb+1 → Diamond' },
  '1-2': { pattern: 'arrow',     label: '🤞 Thumb+2 → Cupid Arrow' },
  '1-3': { pattern: 'galaxy',    label: '🤟 Thumb+3 → Galaxy' },
  '1-4': { pattern: null,        label: '🖐️ Open → Disperse' },
};

// ── Text-to-Particles ──
function textToParticles(text, fontSize, count) {
  const canvas = document.getElementById('text-canvas');
  const ctx = canvas.getContext('2d');
  canvas.width = 700;
  canvas.height = 180;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = '#ffffff';
  ctx.font = `300 ${fontSize}px Inter, Arial, sans-serif`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  if (ctx.letterSpacing !== undefined) ctx.letterSpacing = '8px';
  ctx.fillText(text, canvas.width / 2, canvas.height / 2);

  const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
  const pixels = imageData.data;
  const filledPixels = [];
  // Sample every 4th pixel for less density
  for (let y = 0; y < canvas.height; y += 4) {
    for (let x = 0; x < canvas.width; x += 4) {
      const idx = (y * canvas.width + x) * 4;
      if (pixels[idx + 3] > 100) {
        filledPixels.push({ x, y });
      }
    }
  }

  const positions = [];
  const scaleX = 10 / canvas.width;
  const scaleY = 5 / canvas.height;
  for (let i = 0; i < count; i++) {
    if (filledPixels.length === 0) {
      positions.push(
        (Math.random() - 0.5) * 4,
        (Math.random() - 0.5) * 2,
        (Math.random() - 0.5) * 1
      );
    } else {
      const p = filledPixels[Math.floor(Math.random() * filledPixels.length)];
      const px = (p.x - canvas.width / 2) * scaleX;
      const py = -(p.y - canvas.height / 2) * scaleY;
      const pz = (Math.random() - 0.5) * 0.4;
      positions.push(px, py, pz);
    }
  }
  return new Float32Array(positions);
}

// ── Pattern generators ──
function generatePattern(name) {
  const positions = [];
  const n = PARTICLE_COUNT;
  switch (name) {
    case 'heart':
      for (let i = 0; i < n; i++) {
        const u = Math.random() * Math.PI * 2;
        const v = Math.random() * Math.PI;
        const r = 1 + Math.random() * 0.08;
        const x = r * 2.0 * Math.pow(Math.sin(v), 3) * Math.cos(u);
        const y = r * (1.8 * Math.cos(v) - 0.55 * Math.cos(2*v) - 0.25 * Math.cos(3*v) - 0.1 * Math.cos(4*v));
        const z = r * 2.0 * Math.pow(Math.sin(v), 3) * Math.sin(u);
        positions.push(x, y, z);
      }
      return new Float32Array(positions);

    case 'rose': {
      for (let i = 0; i < n; i++) {
        const layer = Math.random();
        if (layer < 0.7) {
          const petalLayer = Math.floor(Math.random() * 4);
          const layerRadius = 0.5 + petalLayer * 0.6;
          const theta = Math.random() * Math.PI * 2;
          const petalAngle = theta % (Math.PI / 2.5);
          const petalDist = Math.random() * layerRadius;
          const curlUp = Math.pow(petalDist / layerRadius, 1.5) * (1.2 + petalLayer * 0.4);
          const curlInward = Math.cos(petalAngle * 2.5) * 0.3 * petalDist;
          const x = Math.cos(theta) * petalDist + (Math.random() - 0.5) * 0.08;
          const z = Math.sin(theta) * petalDist + (Math.random() - 0.5) * 0.08;
          const y = curlUp + curlInward + (Math.random() - 0.5) * 0.1;
          positions.push(x * 1.8, y * 1.2 - 0.5, z * 1.8);
        } else if (layer < 0.85) {
          const t = Math.random() * Math.PI * 4;
          const r = Math.random() * 0.3;
          const x = r * Math.cos(t) * 0.5;
          const z = r * Math.sin(t) * 0.5;
          const y = t * 0.12 + 1.0 + (Math.random() - 0.5) * 0.15;
          positions.push(x * 1.8, y * 1.2 - 0.5, z * 1.8);
        } else {
          const t = Math.random();
          const stemY = -t * 4;
          const sway = Math.sin(t * 3) * 0.15;
          const x = sway + (Math.random() - 0.5) * 0.08;
          const z = (Math.random() - 0.5) * 0.08;
          positions.push(x, stemY, z);
        }
      }
      return new Float32Array(positions);
    }

    case 'galaxy':
      for (let i = 0; i < n; i++) {
        const arm = Math.floor(Math.random() * 3);
        const dist = Math.random() * 4;
        const angle = dist * 1.8 + (arm * Math.PI * 2) / 3;
        const spread = (0.3 + dist * 0.15) * (Math.random() - 0.5);
        const x = Math.cos(angle) * dist + spread;
        const z = Math.sin(angle) * dist + spread;
        const y = (Math.random() - 0.5) * 0.3 * (1 - dist / 4);
        positions.push(x, y, z);
      }
      return new Float32Array(positions);

    case 'diamond':
      for (let i = 0; i < n; i++) {
        const u = Math.random() * Math.PI * 2;
        const v = Math.random() * Math.PI;
        const facets = 8;
        const snapU = Math.round(u / (Math.PI * 2 / facets)) * (Math.PI * 2 / facets);
        const blend = 0.6;
        const su = snapU * blend + u * (1 - blend);
        const r = 2.5 * (1 - Math.abs(Math.cos(v)) * 0.3) + (Math.random() - 0.5) * 0.15;
        const x = r * Math.sin(v) * Math.cos(su);
        const y = r * Math.cos(v) * 1.5;
        const z = r * Math.sin(v) * Math.sin(su);
        positions.push(x, y, z);
      }
      return new Float32Array(positions);

    case 'iloveu':
      return textToParticles('I  Love  U', 64, n);

    case 'cilla':
      return textToParticles('C i l l a', 80, n);

    case 'lips': {
      // Lips / kiss shape — two overlapping ellipses
      for (let i = 0; i < n; i++) {
        const lip = Math.random() > 0.5 ? 1 : -1; // upper or lower lip
        const t = (Math.random() - 0.5) * Math.PI; // angle along lip
        const r = 1 + Math.random() * 0.1;
        const x = r * Math.cos(t) * 2.5;
        const baseY = lip === 1
          ? Math.sin(t) * 0.9 + 0.3
          : -Math.sin(t) * 1.1 - 0.2;
        // Cupid's bow on upper lip
        const bow = lip === 1 ? -Math.abs(Math.cos(t * 1.5)) * 0.4 : 0;
        const y = baseY + bow + (Math.random() - 0.5) * 0.15;
        const z = (Math.random() - 0.5) * 0.5;
        positions.push(x, y, z);
      }
      return new Float32Array(positions);
    }

    case 'butterfly': {
      for (let i = 0; i < n; i++) {
        const wing = Math.random() > 0.5 ? 1 : -1;
        const t = Math.random() * Math.PI;
        // Wing shape: polar rose-like curve
        const r = (2.5 * Math.sin(2 * t) + 0.5) * (0.7 + Math.random() * 0.3);
        const x = wing * r * Math.sin(t);
        const y = r * Math.cos(t);
        const z = wing * Math.sin(t * 2) * 0.4 + (Math.random() - 0.5) * 0.2;
        if (Math.random() > 0.92) {
          // Body spine
          const by = (Math.random() - 0.5) * 3;
          positions.push((Math.random() - 0.5) * 0.1, by, (Math.random() - 0.5) * 0.1);
        } else {
          positions.push(x, y, z);
        }
      }
      return new Float32Array(positions);
    }

    case 'arrow': {
      // Cupid's arrow — shaft + heart-tipped arrowhead + feathered tail
      for (let i = 0; i < n; i++) {
        const section = Math.random();
        if (section < 0.5) {
          // Shaft
          const t = Math.random();
          const x = (t - 0.5) * 8;
          const y = (Math.random() - 0.5) * 0.08;
          const z = (Math.random() - 0.5) * 0.08;
          positions.push(x, y, z);
        } else if (section < 0.8) {
          // Heart arrowhead (small heart at tip)
          const u = Math.random() * Math.PI * 2;
          const v = Math.random() * Math.PI;
          const s = 0.35 + Math.random() * 0.05;
          const hx = s * Math.pow(Math.sin(v), 3) * Math.cos(u);
          const hy = s * (Math.cos(v) - 0.3 * Math.cos(2*v) - 0.15 * Math.cos(3*v));
          const hz = s * Math.pow(Math.sin(v), 3) * Math.sin(u) * 0.5;
          positions.push(hx + 4, hy, hz);
        } else {
          // Feathered tail
          const side = Math.random() > 0.5 ? 1 : -1;
          const t = Math.random() * 0.8;
          const x = -4 - t * 0.5;
          const y = side * (0.1 + t * 0.6) + (Math.random() - 0.5) * 0.1;
          const z = (Math.random() - 0.5) * 0.15;
          positions.push(x, y, z);
        }
      }
      return new Float32Array(positions);
    }

    default:
      return new Float32Array(n * 3);
  }
}

function generateDispersed() {
  const arr = new Float32Array(PARTICLE_COUNT * 3);
  for (let i = 0; i < PARTICLE_COUNT; i++) {
    const theta = Math.random() * Math.PI * 2;
    const phi = Math.acos(2 * Math.random() - 1);
    const r = DISPERSION_RADIUS * Math.cbrt(Math.random());
    arr[i * 3]     = r * Math.sin(phi) * Math.cos(theta);
    arr[i * 3 + 1] = r * Math.sin(phi) * Math.sin(theta);
    arr[i * 3 + 2] = r * Math.cos(phi);
  }
  return arr;
}

// ── THREE.JS ──
const container = document.getElementById('canvas-container');
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.toneMapping = THREE.ReinhardToneMapping;
renderer.toneMappingExposure = 1.5;
renderer.setClearColor(0x08080e, 1);
container.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x08080e);

const camera = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 100);
camera.position.set(0, 2, 8);

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = 0.05;
controls.autoRotate = true;
controls.autoRotateSpeed = 0.8;
controls.maxDistance = 25;
controls.minDistance = 3;

let patternPos = generatePattern('heart');
let dispersedPos = generateDispersed();
const currentPos = new Float32Array(PARTICLE_COUNT * 3);
const sizes = new Float32Array(PARTICLE_COUNT);
const alphas = new Float32Array(PARTICLE_COUNT);

for (let i = 0; i < PARTICLE_COUNT * 3; i++) currentPos[i] = patternPos[i];
for (let i = 0; i < PARTICLE_COUNT; i++) {
  sizes[i] = 0.3 + Math.random() * 0.4;
  alphas[i] = 0.6 + Math.random() * 0.4;
}

const geometry = new THREE.BufferGeometry();
geometry.setAttribute('position', new THREE.BufferAttribute(currentPos, 3));
geometry.setAttribute('aSize', new THREE.BufferAttribute(sizes, 1));
geometry.setAttribute('aAlpha', new THREE.BufferAttribute(alphas, 1));

const vertexShader = `
  attribute float aSize;
  attribute float aAlpha;
  varying float vAlpha;
  varying vec3 vPos;
  uniform float uScale;
  void main() {
    vAlpha = aAlpha;
    vPos = position;
    vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
    gl_PointSize = aSize * uScale * (80.0 / -mvPosition.z);
    gl_Position = projectionMatrix * mvPosition;
  }
`;
const fragmentShader = `
  varying float vAlpha;
  varying vec3 vPos;
  uniform vec3 uColor;
  uniform float uTime;
  void main() {
    float d = length(gl_PointCoord - 0.5) * 2.0;
    if (d > 1.0) discard;
    float glow = exp(-d * d * 3.0);
    float shimmer = 0.85 + 0.15 * sin(uTime * 2.0 + vPos.x * 3.0 + vPos.y * 5.0);
    vec3 col = uColor * (0.7 + 0.3 * glow) * shimmer;
    gl_FragColor = vec4(col, vAlpha * glow * 0.9);
  }
`;

const material = new THREE.ShaderMaterial({
  uniforms: {
    uColor: { value: currentColor },
    uScale: { value: 1.0 },
    uTime: { value: 0 },
  },
  vertexShader,
  fragmentShader,
  transparent: true,
  blending: THREE.AdditiveBlending,
  depthWrite: false,
});

const particles = new THREE.Points(geometry, material);
scene.add(particles);

const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloomPass = new UnrealBloomPass(
  new THREE.Vector2(window.innerWidth, window.innerHeight), 0.6, 0.4, 0.4
);
composer.addPass(bloomPass);

window.addEventListener('resize', () => {
  const w = window.innerWidth, h = window.innerHeight;
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
  renderer.setSize(w, h);
  composer.setSize(w, h);
});

// ── Switch pattern helper ──
let oldPatternPos = patternPos;
let morphProgress = 1;

function switchPattern(name) {
  if (name === currentPattern) return;
  oldPatternPos = new Float32Array(patternPos);
  currentPattern = name;
  patternPos = generatePattern(name);
  dispersedPos = generateDispersed();
  morphProgress = 0;

  // Highlight active button
  document.querySelector('.pattern-btn.active')?.classList.remove('active');
  const btn = document.querySelector(`.pattern-btn[data-pattern="${name}"]`);
  if (btn) btn.classList.add('active');
}

// ── Animation ──
const clock = new THREE.Clock();
function animate() {
  requestAnimationFrame(animate);
  const elapsed = clock.getElapsedTime();

  gestureOpenness += (targetOpenness - gestureOpenness) * 0.06;
  if (morphProgress < 1) morphProgress = Math.min(1, morphProgress + MORPH_SPEED);

  const posAttr = geometry.getAttribute('position');
  for (let i = 0; i < PARTICLE_COUNT; i++) {
    const i3 = i * 3;
    const px = oldPatternPos[i3]     * (1 - morphProgress) + patternPos[i3]     * morphProgress;
    const py = oldPatternPos[i3 + 1] * (1 - morphProgress) + patternPos[i3 + 1] * morphProgress;
    const pz = oldPatternPos[i3 + 2] * (1 - morphProgress) + patternPos[i3 + 2] * morphProgress;
    const t = gestureOpenness;
    posAttr.array[i3]     = px * (1 - t) + dispersedPos[i3]     * t;
    posAttr.array[i3 + 1] = py * (1 - t) + dispersedPos[i3 + 1] * t;
    posAttr.array[i3 + 2] = pz * (1 - t) + dispersedPos[i3 + 2] * t;
  }
  posAttr.needsUpdate = true;

  material.uniforms.uColor.value.lerp(targetColor, 0.05);
  material.uniforms.uTime.value = elapsed;
  material.uniforms.uScale.value = 1.0 - gestureOpenness * 0.4;
  particles.rotation.y += 0.001;
  controls.update();
  composer.render();
}
animate();

// Hide loading
const loadingOverlay = document.getElementById('loading-overlay');
loadingOverlay.classList.add('fade-out');
setTimeout(() => loadingOverlay.remove(), 700);

// ── Manual pattern buttons ──
document.querySelectorAll('.pattern-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const p = btn.dataset.pattern;
    targetOpenness = 0;
    switchPattern(p);
    showToast('Pattern: ' + btn.title);
  });
});

// ── Color picker ──
const colorPicker = document.getElementById('color-picker');
const colorHexSpan = document.getElementById('color-hex');
colorPicker.addEventListener('input', e => {
  targetColor = new THREE.Color(e.target.value);
  colorHexSpan.textContent = e.target.value;
});

// ── Fullscreen ──
document.getElementById('btn-fullscreen').addEventListener('click', () => {
  if (!document.fullscreenElement) {
    document.documentElement.requestFullscreen().catch(() => {});
    document.querySelector('#btn-fullscreen .material-symbols-outlined').textContent = 'fullscreen_exit';
  } else {
    document.exitFullscreen();
    document.querySelector('#btn-fullscreen .material-symbols-outlined').textContent = 'fullscreen';
  }
});

// ── Panel toggle ──
document.getElementById('btn-hide-panel').addEventListener('click', () => {
  document.getElementById('ui-panel').classList.toggle('hidden');
});
document.getElementById('toggle-panel').addEventListener('click', () => {
  document.getElementById('ui-panel').classList.toggle('hidden');
});

// ── Toast ──
function showToast(msg) {
  const t = document.getElementById('info-toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2200);
}

// ── Reliable finger detection: thumb (boolean) + other finger count ──
function detectGesture(lm) {
  const wrist = lm[0];

  // Thumb: tip(4) further from wrist than ip(3) in x-axis
  const thumbDist = Math.abs(lm[4].x - wrist.x);
  const thumbIpDist = Math.abs(lm[3].x - wrist.x);
  const thumbUp = thumbDist > thumbIpDist + 0.02;

  // Count non-thumb fingers that are up (tip above pip)
  let otherCount = 0;
  if (lm[8].y  < lm[6].y)  otherCount++; // Index
  if (lm[12].y < lm[10].y) otherCount++; // Middle
  if (lm[16].y < lm[14].y) otherCount++; // Ring
  if (lm[20].y < lm[18].y) otherCount++; // Pinky

  const key = (thumbUp ? '1' : '0') + '-' + otherCount;
  return { key, thumbUp, otherCount };
}

// Gesture debounce
let lastGestureKey = null;
let gestureStableTime = 0;
const GESTURE_DEBOUNCE_MS = 400;

function highlightGesture(key) {
  document.querySelectorAll('.gesture-row').forEach(r => r.classList.remove('highlight'));
  if (key) {
    const el = document.getElementById('g-' + key);
    if (el) el.classList.add('highlight');
  }
}

// ── MediaPipe ──
document.getElementById('btn-camera').addEventListener('click', () => {
  const btn = document.getElementById('btn-camera');
  const camCont = document.getElementById('webcam-container');

  if (cameraEnabled) {
    cameraEnabled = false;
    btn.classList.remove('active-cam');
    btn.querySelector('span:last-child').textContent = 'Enable Gesture';
    btn.querySelector('.material-symbols-outlined').textContent = 'videocam';
    camCont.classList.remove('visible');
    targetOpenness = 0;
    lastGestureKey = null;
    highlightGesture(null);
    if (mpCamera) { mpCamera.stop(); mpCamera = null; }
    showToast('Camera disabled');
    return;
  }

  cameraEnabled = true;
  btn.classList.add('active-cam');
  btn.querySelector('span:last-child').textContent = 'Disable Gesture';
  btn.querySelector('.material-symbols-outlined').textContent = 'videocam_off';
  camCont.classList.add('visible');
  showToast('Starting camera…gesture to switch patterns!');

  const videoEl = document.getElementById('webcam-video');
  if (!mpHands) {
    mpHands = new Hands({
      locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}`
    });
    mpHands.setOptions({
      maxNumHands: 1,
      modelComplexity: 1,
      minDetectionConfidence: 0.6,
      minTrackingConfidence: 0.5,
    });
    mpHands.onResults(onHandResults);
  }
  mpCamera = new Camera(videoEl, {
    onFrame: async () => {
      if (mpHands && cameraEnabled) await mpHands.send({ image: videoEl });
    },
    width: 320, height: 240,
  });
  mpCamera.start();
});

function onHandResults(results) {
  if (!cameraEnabled) return;
  const statusEl = document.getElementById('gesture-status');

  if (results.multiHandLandmarks && results.multiHandLandmarks.length > 0) {
    const lm = results.multiHandLandmarks[0];
    const { key, thumbUp, otherCount } = detectGesture(lm);
    const gesture = GESTURE_TABLE[key];

    // Debounce
    const now = performance.now();
    if (key !== lastGestureKey) {
      lastGestureKey = key;
      gestureStableTime = now;
    }

    if (gesture) {
      statusEl.textContent = gesture.label;
      highlightGesture(key);
    } else {
      statusEl.textContent = (thumbUp ? '👍+' : '') + otherCount + ' fingers';
      highlightGesture(null);
    }

    if (now - gestureStableTime > GESTURE_DEBOUNCE_MS && gesture) {
      if (gesture.pattern === null) {
        targetOpenness = 1;
      } else {
        targetOpenness = 0;
        if (gesture.pattern !== currentPattern) {
          switchPattern(gesture.pattern);
          showToast(gesture.label);
        }
      }
    }
  } else {
    statusEl.textContent = 'Waiting for hand…';
    highlightGesture(null);
  }
}

// ── Info ──
document.getElementById('particle-info').textContent = PARTICLE_COUNT.toLocaleString() + ' particles';
showToast('Happy Valentine\'s Day, Cilla! 💖');
console.log('✅ Particle System initialized');
</script>
</body>
</html>
"""

st.components.v1.html(HTML_APP, height=900, scrolling=False)
