import React, { useRef, useEffect, useState } from 'react';
import * as THREE from 'three';

const ParticleSphere = ({ isSpeaking, isListening, isProcessing }) => {
  const containerRef = useRef(null);
  const sceneRef = useRef(null);
  const cameraRef = useRef(null);
  const rendererRef = useRef(null);
  const sphereRef = useRef(null);
  const ringsRef = useRef([]);
  const accentParticlesRef = useRef(null);
  const animationIdRef = useRef(null);

  const [isInitialized, setIsInitialized] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    console.log('ParticleSphere mounting...', { isSpeaking, isListening, isProcessing });
    
    // Wait for container to have dimensions
    const initThreeJS = () => {
      if (!containerRef.current) {
        console.error('Container ref is null');
        setError('Container ref is null');
        return;
      }

      console.log('Container dimensions:', {
        width: containerRef.current.clientWidth,
        height: containerRef.current.clientHeight
      });

      if (containerRef.current.clientWidth === 0 || containerRef.current.clientHeight === 0) {
        console.warn('Container has no dimensions, retrying...');
        setTimeout(initThreeJS, 100);
        return;
      }

      // Scene setup
      const scene = new THREE.Scene();
      sceneRef.current = scene;

      // Camera setup
      const camera = new THREE.PerspectiveCamera(
        75,
        containerRef.current.clientWidth / containerRef.current.clientHeight,
        0.1,
        1000
      );
      camera.position.z = 5;
      cameraRef.current = camera;

      // Renderer setup
      const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
      renderer.setSize(containerRef.current.clientWidth, containerRef.current.clientHeight);
      renderer.setPixelRatio(window.devicePixelRatio);
      containerRef.current.appendChild(renderer.domElement);
      rendererRef.current = renderer;

      // Create main particle sphere
      const particleCount = 3000;
      const geometry = new THREE.BufferGeometry();
      const positions = new Float32Array(particleCount * 3);
      const colors = new Float32Array(particleCount * 3);
      const originalPositions = new Float32Array(particleCount * 3);

      for (let i = 0; i < particleCount; i++) {
        const theta = Math.random() * Math.PI * 2;
        const phi = Math.acos(2 * Math.random() - 1);
        const radius = 2;

        const x = radius * Math.sin(phi) * Math.cos(theta);
        const y = radius * Math.sin(phi) * Math.sin(theta);
        const z = radius * Math.cos(phi);

        positions[i * 3] = x;
        positions[i * 3 + 1] = y;
        positions[i * 3 + 2] = z;
        originalPositions[i * 3] = x;
        originalPositions[i * 3 + 1] = y;
        originalPositions[i * 3 + 2] = z;

        // JARVIS cyan/teal colors with variation
        const colorVariation = Math.random();
        if (colorVariation > 0.9) {
          colors[i * 3] = 1.0;
          colors[i * 3 + 1] = 0.8;
          colors[i * 3 + 2] = 0.0;
        } else {
          colors[i * 3] = 0.0;
          colors[i * 3 + 1] = 0.95 + Math.random() * 0.05;
          colors[i * 3 + 2] = 1.0;
        }
      }

      geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
      geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));

      const material = new THREE.PointsMaterial({
        size: 0.03,
        vertexColors: true,
        transparent: true,
        opacity: 0.9,
        blending: THREE.AdditiveBlending
      });

      const sphere = new THREE.Points(geometry, material);
      scene.add(sphere);
      sphereRef.current = sphere;

      // Create concentric rings
      const rings = [];
      const ringCount = 5;
      for (let i = 0; i < ringCount; i++) {
        const ringGeometry = new THREE.RingGeometry(
          2.2 + i * 0.3,
          2.3 + i * 0.3,
          64
        );
        const ringMaterial = new THREE.MeshBasicMaterial({
          color: 0x00f2fe,
          transparent: true,
          opacity: 0.3 - i * 0.05,
          side: THREE.DoubleSide
        });
        const ring = new THREE.Mesh(ringGeometry, ringMaterial);
        ring.rotation.x = Math.PI / 2 + (i * 0.1);
        ring.rotation.y = i * 0.2;
        scene.add(ring);
        rings.push(ring);
      }
      ringsRef.current = rings;

      // Create orbiting accent particles
      const accentCount = 200;
      const accentGeometry = new THREE.BufferGeometry();
      const accentPositions = new Float32Array(accentCount * 3);
      const accentColors = new Float32Array(accentCount * 3);

      for (let i = 0; i < accentCount; i++) {
        const angle = (i / accentCount) * Math.PI * 2;
        const radius = 2.8 + Math.random() * 0.5;
        
        accentPositions[i * 3] = radius * Math.cos(angle);
        accentPositions[i * 3 + 1] = (Math.random() - 0.5) * 0.5;
        accentPositions[i * 3 + 2] = radius * Math.sin(angle);

        accentColors[i * 3] = 1.0;
        accentColors[i * 3 + 1] = 0.9;
        accentColors[i * 3 + 2] = 0.0;
      }

      accentGeometry.setAttribute('position', new THREE.BufferAttribute(accentPositions, 3));
      accentGeometry.setAttribute('color', new THREE.BufferAttribute(accentColors, 3));

      const accentMaterial = new THREE.PointsMaterial({
        size: 0.06,
        vertexColors: true,
        transparent: true,
        opacity: 0.8,
        blending: THREE.AdditiveBlending
      });

      const accentParticles = new THREE.Points(accentGeometry, accentMaterial);
      scene.add(accentParticles);
      accentParticlesRef.current = accentParticles;

      // Add inner core glow
      const coreGeometry = new THREE.SphereGeometry(1.5, 32, 32);
      const coreMaterial = new THREE.MeshBasicMaterial({
        color: 0x00f2fe,
        transparent: true,
        opacity: 0.1,
        blending: THREE.AdditiveBlending
      });
      const core = new THREE.Mesh(coreGeometry, coreMaterial);
      scene.add(core);

      // Add ambient light
      const ambientLight = new THREE.AmbientLight(0x00f1fe, 0.5);
      scene.add(ambientLight);

      // Add point lights
      const pointLight1 = new THREE.PointLight(0x00f1fe, 1, 100);
      pointLight1.position.set(10, 10, 10);
      scene.add(pointLight1);

      const pointLight2 = new THREE.PointLight(0xffff00, 0.5, 100);
      pointLight2.position.set(-10, -10, 10);
      scene.add(pointLight2);

      // Animation
      let time = 0;
      const animate = () => {
        animationIdRef.current = requestAnimationFrame(animate);
        time += 0.01;

        let rotationSpeed = 0.003;
        let pulseSpeed = 1;
        let particleSize = 0.03;
        let sphereScale = 1;

        if (isSpeaking) {
          rotationSpeed = 0.008;
          pulseSpeed = 8;
          particleSize = 0.05;
          sphereScale = 1.15 + Math.sin(time * pulseSpeed) * 0.1;
          core.material.opacity = 0.3 + Math.sin(time * pulseSpeed) * 0.2;
        } else if (isListening) {
          rotationSpeed = 0.005;
          pulseSpeed = 4;
          particleSize = 0.04;
          sphereScale = 1.08 + Math.sin(time * pulseSpeed) * 0.05;
          core.material.opacity = 0.2 + Math.sin(time * pulseSpeed) * 0.1;
        } else if (isProcessing) {
          rotationSpeed = 0.006;
          pulseSpeed = 6;
          particleSize = 0.045;
          sphereScale = 1.1 + Math.sin(time * pulseSpeed) * 0.08;
          core.material.opacity = 0.25 + Math.sin(time * pulseSpeed) * 0.15;
        } else {
          sphereScale = 1;
          core.material.opacity = 0.1;
        }

        sphere.rotation.y += rotationSpeed;
        sphere.rotation.x += rotationSpeed * 0.5;
        sphere.scale.setScalar(sphereScale);
        material.size = particleSize;

        const posArray = sphere.geometry.attributes.position.array;
        for (let i = 0; i < particleCount; i++) {
          const i3 = i * 3;
          const ox = originalPositions[i3];
          const oy = originalPositions[i3 + 1];
          const oz = originalPositions[i3 + 2];

          const wave = isSpeaking ? Math.sin(time * pulseSpeed + ox * 2) * 0.1 : 0;
          const distortion = isSpeaking ? 0.05 : 0;

          posArray[i3] = ox * (1 + wave + distortion);
          posArray[i3 + 1] = oy * (1 + wave + distortion);
          posArray[i3 + 2] = oz * (1 + wave + distortion);
        }
        sphere.geometry.attributes.position.needsUpdate = true;

        rings.forEach((ring, i) => {
          ring.rotation.z += rotationSpeed * (1 + i * 0.2);
          ring.rotation.x = Math.PI / 2 + Math.sin(time + i) * 0.1;
          ring.scale.setScalar(sphereScale * (1 + i * 0.1));
        });

        accentParticles.rotation.y -= rotationSpeed * 1.5;
        accentParticles.rotation.x += rotationSpeed * 0.3;
        
        if (isSpeaking) {
          const accentPos = accentParticles.geometry.attributes.position.array;
          for (let i = 0; i < accentCount; i++) {
            const i3 = i * 3;
            const originalRadius = 2.8 + (i % 5) * 0.1;
            const pulseRadius = originalRadius + Math.sin(time * pulseSpeed + i) * 0.2;
            const angle = Math.atan2(accentPos[i3 + 2], accentPos[i3]);
            
            accentPos[i3] = pulseRadius * Math.cos(angle);
            accentPos[i3 + 2] = pulseRadius * Math.sin(angle);
          }
          accentParticles.geometry.attributes.position.needsUpdate = true;
          accentMaterial.size = 0.08;
        } else {
          accentMaterial.size = 0.06;
        }

        core.scale.setScalar(sphereScale * 0.7);

        renderer.render(scene, camera);
      };

      animate();

      const handleResize = () => {
        if (!containerRef.current) return;
        camera.aspect = containerRef.current.clientWidth / containerRef.current.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(containerRef.current.clientWidth, containerRef.current.clientHeight);
      };

      window.addEventListener('resize', handleResize);
      
      setIsInitialized(true);
      console.log('ParticleSphere initialized successfully');
    };

    try {
      initThreeJS();
    } catch (err) {
      console.error('Failed to initialize ParticleSphere:', err);
      setError(err.message);
    }

    return () => {
      window.removeEventListener('resize', () => {});
      cancelAnimationFrame(animationIdRef.current);
      if (rendererRef.current) {
        rendererRef.current.dispose();
      }
      if (sphereRef.current) {
        sphereRef.current.geometry.dispose();
        sphereRef.current.material.dispose();
      }
      if (accentParticlesRef.current) {
        accentParticlesRef.current.geometry.dispose();
        accentParticlesRef.current.material.dispose();
      }
      if (ringsRef.current.length > 0) {
        ringsRef.current.forEach(ring => {
          ring.geometry.dispose();
          ring.material.dispose();
        });
      }
      if (containerRef.current && rendererRef.current && rendererRef.current.domElement) {
        containerRef.current.removeChild(rendererRef.current.domElement);
      }
    };
  }, [isSpeaking, isListening, isProcessing]);

  return (
    <div 
      ref={containerRef} 
      className="w-full h-full rounded-full border-2 border-primary/30 relative overflow-hidden"
      style={{ minHeight: '200px' }}
    >
      {!isInitialized && !error && (
        <div className="absolute inset-0 flex items-center justify-center text-primary text-xs">
          Loading...
        </div>
      )}
      {error && (
        <div className="absolute inset-0 flex items-center justify-center text-secondary text-xs text-center p-2">
          Error: {error}
        </div>
      )}
    </div>
  );
};

export default ParticleSphere;
