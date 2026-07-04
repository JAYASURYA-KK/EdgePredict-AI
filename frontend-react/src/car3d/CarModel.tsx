import { useRef, useEffect, useState } from "react";
import { useFrame } from "@react-three/fiber";
import { useGLTF } from "@react-three/drei";
import * as THREE from "three";

/* ─────────────────────────────────────────────────────────────
   Props & helpers
   ───────────────────────────────────────────────────────────── */

export interface CarModelProps {
  anomalyType: string | null;
  severity: string;
  isAnomaly: boolean;
  probabilities?: Record<string, number>;
}

export function getAnomalyKey(component: string): string | null {
  const c = component.toLowerCase();
  if (c.includes("engine")) return "engine";
  if (c.includes("battery")) return "battery";
  if (c.includes("cooling")) return "cooling";
  if (c.includes("sensor")) return "sensor";
  return null;
}

/* ─────────────────────────────────────────────────────────────
   Part map & colors
   ───────────────────────────────────────────────────────────── */

const PART_MAP: Record<string, string[]> = {
  engine: ["engine", "motor"],
  battery: ["battery"],
  cooling: ["cooling", "radiator"],
  sensor: ["sensor", "lidar", "radar"],
};

const PART_COLORS: Record<string, { normal: string; warning: string; critical: string }> = {
  engine: { normal: "#f97316", warning: "#facc15", critical: "#ef4444" },
  battery: { normal: "#a855f7", warning: "#facc15", critical: "#ef4444" },
  cooling: { normal: "#eab308", warning: "#facc15", critical: "#ef4444" },
  sensor: { normal: "#3b82f6", warning: "#facc15", critical: "#ef4444" },
};

/* ─────────────────────────────────────────────────────────────
   Animated scan line
   ───────────────────────────────────────────────────────────── */

function ScanLine() {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((state) => {
    if (!ref.current) return;
    ref.current.position.y = -0.5 + ((state.clock.elapsedTime * 0.4) % 2.5);
    const mat = ref.current.material as THREE.MeshBasicMaterial;
    mat.opacity = 0.05 + Math.sin(state.clock.elapsedTime * 2.5) * 0.025;
  });
  return (
    <mesh ref={ref} rotation={[Math.PI / 2, 0, 0]}>
      <planeGeometry args={[5, 8]} />
      <meshBasicMaterial color="#38bdf8" transparent opacity={0.06} depthWrite={false} side={THREE.DoubleSide} />
    </mesh>
  );
}

/* ─────────────────────────────────────────────────────────────
   Main CarModel — auto-scales to TARGET_SIZE units
   ───────────────────────────────────────────────────────────── */

const TARGET_SIZE = 6; // units in 3D space — adjust if needed

export default function CarModel({ anomalyType, severity, isAnomaly, probabilities }: CarModelProps) {
  const { scene } = useGLTF("/models/car.glb");
  const [scale, setScale] = useState(1);
  const [offset, setOffset] = useState<[number, number, number]>([0, 0, 0]);

  /* Auto-compute scale and centering offset from bounding box */
  useEffect(() => {
    const box = new THREE.Box3().setFromObject(scene);
    const size = new THREE.Vector3();
    const center = new THREE.Vector3();
    box.getSize(size);
    box.getCenter(center);

    const maxDim = Math.max(size.x, size.y, size.z);
    const s = TARGET_SIZE / maxDim;

    console.log("[CarModel] Raw size:", size, "| Max dim:", maxDim, "| Scale factor:", s);
    console.log("[CarModel] Center offset:", center);

    setScale(s);
    // Move model so its center is at origin
    setOffset([-center.x * s, -center.y * s, -center.z * s]);
  }, [scene]);

  /* Apply highlight colours based on top 2 probabilities */
  useEffect(() => {
    // Determine top 2 highest probability anomalies (excluding Normal)
    const getPartProb = (part: string) => {
      if (!probabilities) {
        return anomalyType === part ? 1 : 0;
      }
      if (part === "engine") return probabilities["Engine"] ?? 0;
      if (part === "battery") return probabilities["Battery"] ?? 0;
      if (part === "cooling") return probabilities["Temperature"] ?? 0;
      if (part === "sensor") return probabilities["Sensor"] ?? 0;
      return 0;
    };

    const sortedParts = ["engine", "battery", "cooling", "sensor"]
      .map((part) => ({ part, prob: getPartProb(part) }))
      .sort((a, b) => b.prob - a.prob);

    scene.traverse((obj) => {
      if (!(obj instanceof THREE.Mesh)) return;

      const name = obj.name.toLowerCase();
      let matched: string | null = null;

      for (const [key, aliases] of Object.entries(PART_MAP)) {
        if (aliases.some((a) => name.includes(a))) {
          matched = key;
          break;
        }
      }

      const srcMat = Array.isArray(obj.material) ? obj.material[0] : obj.material;
      const mat = (srcMat as THREE.MeshStandardMaterial).clone();

      if (matched) {
        let hex = "#15803d"; // Healthy Green
        let intensity = 0.8;
        let changeColor = true;

        if (isAnomaly) {
          // Top-1 highest probability part -> Dark Red
          if (sortedParts[0].part === matched && sortedParts[0].prob > 0) {
            hex = "#991b1b";
            intensity = 1.8;
          }
          // Top-2 highest probability part -> Dark Yellow
          else if (sortedParts[1].part === matched && sortedParts[1].prob > 0) {
            hex = "#ca8a04";
            intensity = 1.0;
          }
        }

        mat.emissive = new THREE.Color(hex);
        mat.emissiveIntensity = intensity;
        if (changeColor) {
          mat.color.set(hex);
        }
      }

      obj.material = mat;
    });
  }, [scene, anomalyType, severity, isAnomaly, probabilities]);

  return (
    <group>
      {/* Auto-scaled, auto-centered model */}
      <group scale={scale} position={offset}>
        <primitive object={scene} dispose={null} />
      </group>

      <ScanLine />
    </group>
  );
}

useGLTF.preload("/models/car.glb");
