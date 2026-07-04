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
      <Suspense
        fallback={
          <div
            style={{
              position: "absolute",
              inset: 0,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              color: "#60a5fa",
              fontSize: "0.9rem",
              letterSpacing: "0.1em",
              background: "transparent",
              zIndex: 10,
            }}
          >
            ⏳ Loading car model...
          </div>
        }
      >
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
