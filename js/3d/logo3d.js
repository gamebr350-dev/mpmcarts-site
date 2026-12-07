// Logo MPMC em 3D (extrudado do vetor). Carregado sob demanda por main.js.
import * as THREE from './three.module.min.js';
import { SVGLoader } from './SVGLoader.js';
import { RoomEnvironment } from './RoomEnvironment.js';

export async function mount(box, base) {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  box.appendChild(cv);
  let R;
  try { R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); }
  catch (e) { cv.remove(); return; }
  R.setPixelRatio(Math.min(devicePixelRatio, 2));
  R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.1;
  const S = new THREE.Scene();
  const C = new THREE.PerspectiveCamera(30, 1, .1, 100); C.position.set(0, 0, 8.5);
  const pm = new THREE.PMREMGenerator(R);
  S.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
  const k = new THREE.PointLight(0xd0a0ff, 60, 30); k.position.set(-3, 2, 4); S.add(k);
  const r2 = new THREE.PointLight(0xa040ff, 70, 30); r2.position.set(4, -1, -2); S.add(r2);
  S.add(new THREE.AmbientLight(0xffffff, .3));
  const face = new THREE.MeshPhysicalMaterial({ color: 0x8a2be2, metalness: .7, roughness: .22, emissive: 0x4a0c8a, emissiveIntensity: .35, clearcoat: 1, clearcoatRoughness: .12 });
  const side = new THREE.MeshPhysicalMaterial({ color: 0xd9d9e6, metalness: 1, roughness: .16 });
  const txt = await fetch(base + 'img/logo-path.svg').then(r => r.text());
  const shapes = new SVGLoader().parse(txt).paths.flatMap(p => SVGLoader.createShapes(p));
  const geo = new THREE.ExtrudeGeometry(shapes, { depth: 46, bevelEnabled: true, bevelThickness: 6, bevelSize: 4, bevelSegments: 4, curveSegments: 10 });
  geo.center(); geo.computeVertexNormals();
  const mesh = new THREE.Mesh(geo, [face, side]); mesh.scale.set(.0062, -.0062, .0062);
  const g = new THREE.Group(); g.add(mesh); S.add(g);
  const size = () => { const w = box.clientWidth, h = box.clientHeight; R.setSize(w, h, false); C.aspect = w / h; C.position.z = w / h < 1 ? 8.5 / (w / h) : 8.5; C.updateProjectionMatrix(); };
  new ResizeObserver(size).observe(box); size();
  let mx = 0, my = 0, vis = true;
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
  new IntersectionObserver(e => { vis = e[0].isIntersecting; }).observe(box);
  box.classList.add('gl-on');
  const t0 = performance.now();
  const frame = t => {
    if (vis) {
      const s = RM ? 1 : 1 - Math.pow(1 - Math.min(1, (t - t0) / 1400), 4);
      g.scale.setScalar(s);
      const spin = RM ? 0 : Math.sin(t / 2600) * .45 + (1 - s) * -3;
      g.rotation.y += (spin + mx * .6 - g.rotation.y) * .06;
      g.rotation.x += (my * .35 - g.rotation.x) * .06;
      g.position.y = RM ? 0 : Math.sin(t / 1500) * .08;
      R.render(S, C);
    }
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
}
