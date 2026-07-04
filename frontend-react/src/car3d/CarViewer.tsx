import { Suspense, useState } from "react";
import { Canvas } from "@react-three/fiber";
import { OrbitControls, ContactShadows, Environment } from "@react-three/drei";
import CarModel, { getAnomalyKey } from "./CarModel";

export { getAnomalyKey };

interface CarViewerProps {
  anomalyType: string | null;
  severity: string;
  isAnomaly: boolean;
  probabilities?: Record<string, number>;
}

/** Instant car SVG placeholder — renders immediately, no network dependency */
function CarFallback() {
  return (
    <div style={{
      position: "absolute",
      inset: 0,
      display: "flex",
      flexDirection: "column",
      alignItems: "center",
      justifyContent: "center",
      background: "radial-gradient(ellipse at 50% 60%, rgba(59,130,246,0.06) 0%, transparent 70%)",
      zIndex: 10,
      gap: 16,
    }}>
      {/* Instant SVG car illustration — no network dependency */}
      <svg
        width="240"
        height="120"
        viewBox="0 0 240 120"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
        style={{
          filter: "drop-shadow(0 0 30px rgba(59,130,246,0.2))",
          animation: "carPulse 2s ease-in-out infinite",
        }}
      >
        {/* Car body */}
        <path
          d="M30 80 L30 55 L55 30 L120 30 L145 55 L210 55 Q225 55 225 70 L225 80 Q225 90 215 90 L205 90 Q195 90 195 80 L195 75 L45 75 L45 80 Q45 90 35 90 L25 90 Q15 90 15 80 Z"
          fill="#1a2a4a"
          stroke="#2a4a8a"
          strokeWidth="2"
        />
        {/* Windshield */}
        <path
          d="M58 33 L55 55 L120 55 L120 33 Z"
          fill="#0f1a33"
          stroke="#3b82f6"
          strokeWidth="1.5"
          opacity="0.8"
        />
        {/* Rear window */}
        <path
          d="M145 55 L140 35 L185 35 L195 55 Z"
          fill="#0f1a33"
          stroke="#3b82f6"
          strokeWidth="1.5"
          opacity="0.8"
        />
        {/* Side windows */}
        <path
          d="M120 33 L120 55 L143 55 L138 33 Z"
          fill="#0f1a33"
          stroke="#3b82f6"
          strokeWidth="1"
          opacity="0.6"
        />
        {/* Hood line */}
        <path
          d="M55 30 Q87 25 120 30"
          stroke="#3b82f6"
          strokeWidth="1"
          opacity="0.4"
          fill="none"
        />
        {/* Door line */}
        <line x1="127" y1="55" x2="127" y2="75" stroke="#2a4a8a" strokeWidth="1" opacity="0.5" />
        <line x1="140" y1="55" x2="140" y2="75" stroke="#2a4a8a" strokeWidth="1" opacity="0.5" />
        {/* Headlight */}
        <rect x="25" y="45" width="6" height="10" rx="3" fill="#3b82f6" opacity="0.7" />
        {/* Taillight */}
        <rect x="209" y="48" width="6" height="8" rx="2" fill="#ef4444" opacity="0.5" />
        {/* Front wheel */}
        <circle cx="70" cy="90" r="18" fill="#0f172a" stroke="#2a4a8a" strokeWidth="2" />
        <circle cx="70" cy="90" r="8" fill="#1e293b" />
        <circle cx="70" cy="90" r="3" fill="#475569" />
        {/* Rear wheel */}
        <circle cx="175" cy="90" r="18" fill="#0f172a" stroke="#2a4a8a" strokeWidth="2" />
        <circle cx="175" cy="90" r="8" fill="#1e293b" />
        <circle cx="175" cy="90" r="3" fill="#475569" />
        {/* Ground shadow */}
        <ellipse cx="120" cy="108" rx="100" ry="5" fill="rgba(59,130,246,0.08)" />
        {/* Animated scan line (CSS-driven, no SVG animate) */}
        <line className="car-scan-line" x1="20" y1="65" x2="220" y2="65"
          stroke="rgba(59,130,246,0.15)" strokeWidth="1" strokeDasharray="4 8" />
      </svg>

      {/* Loading spinner */}
      <div style={{
        display: "flex",
        alignItems: "center",
        gap: 8,
        fontSize: "0.75rem",
        color: "rgba(96, 165, 250, 0.6)",
        letterSpacing: "0.08em",
      }}>
        <div style={{
          width: 14,
          height: 14,
          border: "2px solid rgba(59,130,246,0.2)",
          borderTopColor: "#3b82f6",
          borderRadius: "50%",
          animation: "lrSpin 0.7s linear infinite",
        }} />
        <span>Loading 3D model...</span>
      </div>
    </div>
  );
}

export default function CarViewer({
  anomalyType,
  severity,
  isAnomaly,
  probabilities,
}: CarViewerProps) {
  const [isInteracting, setIsInteracting] = useState(false);

  return (
    <div className="car-viewer-3d" style={{ position: "relative" }}>
      {/* HTML loading overlay — lives OUTSIDE Canvas */}
      <Suspense fallback={<CarFallback />}>
        <Canvas
          camera={{ position: [4, 2.5, 5.5], fov: 50 }}
          gl={{
            antialias: true,
            alpha: true,
            toneMapping: 3, // ACESFilmic
            toneMappingExposure: 1.2,
          }}
          onCreated={({ gl }) => {
            gl.setClearColor(0x0a0e17, 0);
          }}
        >
          {/* null fallback — NO HTML elements allowed inside Canvas */}
          <Suspense fallback={null}>
            {/* HDR environment for photorealistic reflections */}
            <Environment preset="studio" background={false} />

            {/* Lighting */}
            <ambientLight intensity={0.4} />
            <directionalLight position={[8, 10, 6]} intensity={1.6} castShadow={false} />
            <directionalLight position={[-8, 4, -6]} intensity={0.6} />
            <pointLight position={[0, 6, 0]} intensity={0.25} />
            <hemisphereLight args={["#c6dbfc", "#0a0e17", 0.6]} />

            <CarModel
              anomalyType={anomalyType}
              severity={severity}
              isAnomaly={isAnomaly}
              probabilities={probabilities}
            />

            <OrbitControls
              autoRotate={!isInteracting}
              autoRotateSpeed={2.5}
              enableZoom={true}
              enablePan={false}
              minPolarAngle={Math.PI / 6}
              maxPolarAngle={Math.PI / 2.0}
              minDistance={1}
              maxDistance={15}
              target={[0, 0, 0]}
              onStart={() => setIsInteracting(true)}
              onEnd={() => setTimeout(() => setIsInteracting(false), 2000)}
            />

            <ContactShadows
              position={[0, -0.28, 0]}
              opacity={0.5}
              scale={7}
              blur={3}
              color="#020617"
            />

            {/* Subtle grid for spatial reference */}
            <gridHelper args={[8, 16, "#1e293b", "#0f172a"]} position={[0, -0.27, 0]} />
          </Suspense>
        </Canvas>
      </Suspense>

      {/* Controls hint — outside Canvas, perfectly fine */}
      {isInteracting && (
        <div className="car-viewer-hint">Drag to rotate • Scroll to zoom</div>
      )}

      {/* Car component legend */}
      <div className="car-viewer-legend">
        <span className="legend-title">Car Components</span>
        <div className="legend-row">
          <span className="legend-dot" style={{ background: "#f97316" }} />
          <span>Engine</span>
        </div>
        <div className="legend-row">
          <span className="legend-dot" style={{ background: "#a855f7" }} />
          <span>Battery</span>
        </div>
        <div className="legend-row">
          <span className="legend-dot" style={{ background: "#eab308" }} />
          <span>Cooling</span>
        </div>
        <div className="legend-row">
          <span className="legend-dot" style={{ background: "#3b82f6" }} />
          <span>Sensors</span>
        </div>
      </div>
    </div>
  );
}
