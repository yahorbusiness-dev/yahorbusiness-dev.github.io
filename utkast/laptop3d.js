// 3D laptop for the landing page draft (utkast/startsida-v2.html).
// A thin, blue aluminium laptop built from rounded boxes. The page's scroll
// script calls window.laptop3d.set(p) with p from 0 (closed, seen from above)
// to 1 (open, three-quarter view). Rendering happens only when p changes.
import * as THREE from 'three';
import { RoundedBoxGeometry } from '../stitch-assets/vendor/three-0.160.0/RoundedBoxGeometry.js';
import { RoomEnvironment } from '../stitch-assets/vendor/three-0.160.0/RoomEnvironment.js';

const host = document.querySelector('[data-laptop]');
const SCREEN_SRC = host.dataset.screen;

// ---- Renderer -----------------------------------------------------------
let renderer;
try {
  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
} catch (e) {
  host.classList.add('no-webgl');
  window.dispatchEvent(new Event('laptop3d-failed'));
  throw e;
}
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
host.appendChild(renderer.domElement);
renderer.domElement.setAttribute('aria-hidden', 'true');

const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(renderer), 0.04).texture;

const key = new THREE.DirectionalLight(0xffffff, 1.4);
key.position.set(-3, 6, 5);
scene.add(key);
scene.add(new THREE.AmbientLight(0xffffff, 0.25));

const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 100);

// ---- Dimensions (units ~ decimetres) -------------------------------------
const W = 3.0, D = 2.05, TB = 0.07, TL = 0.035, R = 0.09;
const LID_H = D - 0.02;

// ---- Materials: black aluminium, grey keys, white logo --------------------
const body = new THREE.MeshPhysicalMaterial({ color: 0x16181d, metalness: 0.55, roughness: 0.38, clearcoat: 0.45, clearcoatRoughness: 0.3, envMapIntensity: 0.9 });
const well = new THREE.MeshPhysicalMaterial({ color: 0x0b0c0f, metalness: 0.4, roughness: 0.55, envMapIntensity: 0.6 });
const keyMat = new THREE.MeshStandardMaterial({ color: 0x9ca3af, metalness: 0.1, roughness: 0.62 });
const pad = new THREE.MeshPhysicalMaterial({ color: 0x1f2228, metalness: 0.35, roughness: 0.18, clearcoat: 0.8, envMapIntensity: 0.9 });
const bezel = new THREE.MeshStandardMaterial({ color: 0x050608, metalness: 0.2, roughness: 0.3 });
const screenMat = new THREE.MeshBasicMaterial({ color: 0x000000, toneMapped: false });

const laptop = new THREE.Group();
scene.add(laptop);

// ---- Base ----------------------------------------------------------------
const base = new THREE.Mesh(new RoundedBoxGeometry(W, TB, D, 6, R), body);
base.position.y = TB / 2;
laptop.add(base);

// Keyboard well and keys
const kbW = 2.56, kbD = 1.0, kbZ = -D / 2 + 0.2 + kbD / 2;
const wellMesh = new THREE.Mesh(new RoundedBoxGeometry(kbW + 0.06, 0.012, kbD + 0.06, 3, 0.03), well);
wellMesh.position.set(0, TB - 0.002, kbZ);
laptop.add(wellMesh);

const cols = 14, rows = 6, gap = 0.024;
const kw = (kbW - gap * (cols - 1)) / cols, kd = (kbD - gap * (rows - 1)) / rows;
const keyGeo = new RoundedBoxGeometry(kw, 0.012, kd, 2, 0.012);
const keys = new THREE.InstancedMesh(keyGeo, keyMat, cols * rows);
const m = new THREE.Matrix4();
let n = 0;
for (let r = 0; r < rows; r++) {
  for (let c = 0; c < cols; c++) {
    // Space bar row: merge the middle keys into one wide key
    if (r === rows - 1 && c > 3 && c < 9) {
      if (c === 4) {
        const wide = kw * 5 + gap * 4;
        m.compose(new THREE.Vector3(-kbW / 2 + kw / 2 + c * (kw + gap) + (wide - kw) / 2, TB + 0.006, kbZ - kbD / 2 + kd / 2 + r * (kd + gap)), new THREE.Quaternion(), new THREE.Vector3(wide / kw, 1, 1));
        keys.setMatrixAt(n++, m);
      }
      continue;
    }
    const h = r === 0 ? 0.55 : 1; // thin function row
    m.compose(new THREE.Vector3(-kbW / 2 + kw / 2 + c * (kw + gap), TB + 0.006, kbZ - kbD / 2 + kd / 2 + r * (kd + gap) + (r === 0 ? -kd * 0.22 : 0)), new THREE.Quaternion(), new THREE.Vector3(1, 1, h));
    keys.setMatrixAt(n++, m);
  }
}
keys.count = n;
laptop.add(keys);

const padMesh = new THREE.Mesh(new RoundedBoxGeometry(1.25, 0.006, 0.72, 3, 0.05), pad);
padMesh.position.set(0, TB + 0.001, D / 2 - 0.1 - 0.36);
laptop.add(padMesh);

// Front notch to lift the lid
const notch = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.02, 0.03), well);
notch.position.set(0, TB - 0.008, D / 2 - 0.004);
laptop.add(notch);

// Soft contact shadow
const sc = document.createElement('canvas');
sc.width = sc.height = 256;
const sg = sc.getContext('2d');
const grd = sg.createRadialGradient(128, 128, 10, 128, 128, 128);
grd.addColorStop(0, 'rgba(15,23,42,.42)');
grd.addColorStop(.55, 'rgba(15,23,42,.14)');
grd.addColorStop(1, 'rgba(15,23,42,0)');
sg.fillStyle = grd;
sg.fillRect(0, 0, 256, 256);
const shadow = new THREE.Mesh(new THREE.PlaneGeometry(W * 1.55, D * 1.75), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false, toneMapped: false }));
shadow.rotation.x = -Math.PI / 2;
shadow.position.y = -0.002;
laptop.add(shadow);

// ---- Lid (pivots on the back edge of the base) ---------------------------
const hinge = new THREE.Group();
hinge.position.set(0, TB, -D / 2 + 0.02);
laptop.add(hinge);

const lid = new THREE.Mesh(new RoundedBoxGeometry(W, LID_H, TL, 6, Math.min(R, TL / 2 - 0.001)), body);
lid.position.set(0, LID_H / 2, -TL / 2);
hinge.add(lid);

// Black glass front with the screen
const glass = new THREE.Mesh(new RoundedBoxGeometry(W - 0.03, LID_H - 0.03, 0.004, 3, 0.07), bezel);
glass.position.set(0, LID_H / 2, 0.001);
hinge.add(glass);
const sw = W - 0.17, sh = sw * 10 / 16;
const screen = new THREE.Mesh(new THREE.PlaneGeometry(sw, sh), screenMat);
screen.position.set(0, LID_H - 0.075 - sh / 2, 0.0045);
hinge.add(screen);

// White UngEkonom logo (symbol and wordmark) on the back of the lid
const lc = document.createElement('canvas');
lc.width = 1024; lc.height = 256;
const logoTex = new THREE.CanvasTexture(lc);
logoTex.colorSpace = THREE.SRGBColorSpace;
logoTex.anisotropy = 8;
function drawLogo() {
  const g = lc.getContext('2d');
  g.clearRect(0, 0, lc.width, lc.height);
  // Symbol: white rounded square, dark rising line, white dot (brand "white" version)
  g.fillStyle = '#ffffff';
  g.beginPath(); g.roundRect(24, 32, 192, 192, 54); g.fill();
  g.strokeStyle = '#16181d'; g.lineWidth = 16; g.lineCap = g.lineJoin = 'round';
  g.beginPath(); g.moveTo(72, 160); g.lineTo(104, 117); g.lineTo(131, 144); g.lineTo(158, 96); g.stroke();
  g.fillStyle = '#ffffff'; g.lineWidth = 8;
  g.beginPath(); g.arc(158, 96, 13, 0, Math.PI * 2); g.fill(); g.stroke();
  // Wordmark
  g.fillStyle = '#ffffff';
  g.font = '700 108px "Plus Jakarta Sans", system-ui, sans-serif';
  g.textBaseline = 'middle';
  g.fillText('UngEkonom', 262, 132);
  logoTex.needsUpdate = true;
}
drawLogo();
if (document.fonts) document.fonts.load('700 108px "Plus Jakarta Sans"').then(() => { drawLogo(); draw(); }).catch(() => {});
const logo = new THREE.Mesh(new THREE.PlaneGeometry(1.36, 0.34), new THREE.MeshBasicMaterial({ map: logoTex, transparent: true, toneMapped: false }));
logo.position.set(0, LID_H / 2, -TL - 0.001);
logo.rotation.set(0, Math.PI, Math.PI); // readable while the lid is closed
hinge.add(logo);

// ---- Screen texture ------------------------------------------------------
// Textures are cached so switching the screen (elev/lärare) is instant
const loader = new THREE.TextureLoader();
const textures = new Map();
let wanted = SCREEN_SRC;
function loadScreen(src) {
  if (textures.has(src)) return textures.get(src);
  const pr = new Promise(res => loader.load(src, tex => {
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.anisotropy = renderer.capabilities.getMaxAnisotropy();
    res(tex);
  }));
  textures.set(src, pr);
  return pr;
}
function setScreen(src) {
  wanted = src;
  loadScreen(src).then(tex => {
    if (wanted !== src) return;
    screenMat.map = tex;
    screenMat.needsUpdate = true;
    draw();
  });
}
setScreen(SCREEN_SRC);
if (host.dataset.screenAlt) loadScreen(host.dataset.screenAlt);

// ---- Animation state -----------------------------------------------------
const clamp = v => Math.min(1, Math.max(0, v));
const ease = t => 1 - Math.pow(1 - t, 3);
const easeIO = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const mix = (a, b, t) => a + (b - a) * t;
let progress = 0;

function resize() {
  const w = host.clientWidth, h = host.clientHeight;
  if (!w || !h) return;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}

const target = new THREE.Vector3();
const black = new THREE.Color(0x000000), white = new THREE.Color(0xffffff);
function draw() {
  const p = progress;
  const open = easeIO(clamp(p / .7));
  const turn = ease(clamp((p - .05) / .75));
  // Lid: closed (lying forward) -> open about 108 degrees
  hinge.rotation.x = mix(Math.PI / 2, -0.32, open);
  // Screen lights up during the last part of the opening
  screenMat.color.copy(black).lerp(white, clamp((open - .45) / .45));
  // Camera: closed laptop seen at an angle from above -> open three-quarter view
  const elev = mix(48, 15, turn) * Math.PI / 180;
  const azim = mix(-38, -30, turn) * Math.PI / 180;
  const fit = Math.max(1, 1.25 / camera.aspect);
  const dist = mix(7.7, 7.1, turn) * fit;
  target.set(mix(0.05, -0.05, turn), mix(0.0, 0.78, turn), mix(0.15, -0.2, turn));
  camera.position.set(
    target.x + dist * Math.cos(elev) * Math.sin(azim),
    target.y + dist * Math.sin(elev),
    target.z + dist * Math.cos(elev) * Math.cos(azim),
  );
  camera.lookAt(target);
  // A gentle turn of the whole laptop toward the viewer as it opens
  laptop.rotation.y = mix(-0.12, 0.08, turn);
  renderer.render(scene, camera);
}

let queued = false;
function schedule() { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; draw(); }); } }
new ResizeObserver(() => { resize(); schedule(); }).observe(host);
resize();

window.laptop3d = { set(p) { progress = p; schedule(); }, setScreen };
window.dispatchEvent(new Event('laptop3d-ready'));
draw();
