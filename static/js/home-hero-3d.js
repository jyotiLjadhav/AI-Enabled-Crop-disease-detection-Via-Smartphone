import('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js')
    .then(initializeHero)
    .catch(error => console.warn('Three.js could not be loaded; showing the botanical CSS background.', error));

function initializeHero(THREE) {
    'use strict';

    const host = document.getElementById('hero3dCanvas')
        || document.getElementById('detect3dBackground')
        || document.getElementById('auth3dBackground');
    const sceneRoot = host && (
        host.id === 'detect3dBackground'
            ? document.getElementById('detectSection')
            : host.closest('#heroSection') || host.closest('.auth-scene-shell')
    );
    if (!host || !sceneRoot) return;
    const fixedBackground = ['auth3dBackground', 'hero3dCanvas', 'detect3dBackground'].includes(host.id);
    const homeBackground = host.id === 'hero3dCanvas';
    if (homeBackground || host.id === 'detect3dBackground') document.body.appendChild(host);
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 80);
    camera.position.set(0, 0, 13);

    let renderer;
    try {
        renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, powerPreference: 'low-power' });
    } catch (error) {
        console.warn('WebGL is unavailable; showing the botanical CSS background.', error);
        return;
    }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
    renderer.setSize(host.clientWidth || window.innerWidth, host.clientHeight || window.innerHeight, false);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    host.appendChild(renderer.domElement);

    scene.add(new THREE.AmbientLight(0xdff7e7, 2.5));

    const keyLight = new THREE.DirectionalLight(0xeaffd7, 3.3);
    keyLight.position.set(-3, 5, 7);
    scene.add(keyLight);

    const leafLight = new THREE.PointLight(0x75e3a1, 4.2, 14);
    leafLight.position.set(4, 2, 4);
    scene.add(leafLight);

    const brainLight = new THREE.PointLight(0x80e8c2, 2.2, 10);
    brainLight.position.set(-4, 1, 3);
    scene.add(brainLight);

    const sun = new THREE.Mesh(
        new THREE.CircleGeometry(0.3, 48),
        new THREE.MeshBasicMaterial({ color: 0xffe6a3, transparent: true, opacity: 0.96 })
    );
    sun.position.set(-4.2, 1.2, -2.3);
    scene.add(sun);

    const sunHalo = new THREE.Mesh(
        new THREE.CircleGeometry(0.74, 48),
        new THREE.MeshBasicMaterial({ color: 0xffbd63, transparent: true, opacity: 0.14, depthWrite: false })
    );
    sunHalo.position.set(-4.2, 1.2, -2.35);
    scene.add(sunHalo);

    const leafGroup = new THREE.Group();
    scene.add(leafGroup);

    function makeLeaf() {
        const rows = 40;
        const columns = 18;
        const positions = [];
        const indices = [];

        for (let row = 0; row <= rows; row += 1) {
            const t = row / rows;
            const halfWidth = 0.92 * Math.pow(Math.sin(Math.PI * t), 0.82);
            for (let column = 0; column <= columns; column += 1) {
                const u = (column / columns) * 2 - 1;
                const x = u * halfWidth;
                const y = (t - 0.5) * 3.5;
                const z = 0.2 * Math.sin(Math.PI * t) + 0.17 * (1 - Math.abs(u)) * Math.sin(Math.PI * t);
                positions.push(x, y, z);
            }
        }

        for (let row = 0; row < rows; row += 1) {
            for (let column = 0; column < columns; column += 1) {
                const a = row * (columns + 1) + column;
                const b = a + columns + 1;
                indices.push(a, b, a + 1, b, b + 1, a + 1);
            }
        }

        const geometry = new THREE.BufferGeometry();
        geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
        geometry.setIndex(indices);
        geometry.computeVertexNormals();

        const leaf = new THREE.Mesh(geometry, new THREE.MeshPhongMaterial({
            color: 0x4ac36c,
            emissive: 0x0d401f,
            specular: 0xe7ffd1,
            shininess: 82,
            side: THREE.DoubleSide,
            transparent: true,
            opacity: 0.9
        }));
        leafGroup.add(leaf);

        function vein(points, color, opacity, radius) {
            const curve = new THREE.CatmullRomCurve3(points.map(point => new THREE.Vector3(point[0], point[1], point[2])));
            const line = new THREE.Mesh(
                new THREE.TubeGeometry(curve, Math.max(12, points.length * 3), radius, 5, false),
                new THREE.MeshBasicMaterial({ color, transparent: true, opacity })
            );
            leafGroup.add(line);
        }

        vein([[0, -1.72, 0.25], [0, -0.9, 0.38], [0, 0, 0.4], [0, 0.9, 0.38], [0, 1.72, 0.25]], 0xd8ffe2, 0.88, 0.018);
        for (let index = 1; index <= 8; index += 1) {
            const t = index / 9;
            const y = (t - 0.5) * 3.35;
            const width = 0.92 * Math.pow(Math.sin(Math.PI * t), 0.82);
            const startZ = 0.2 * Math.sin(Math.PI * t) + 0.13;
            const endY = y + (t < 0.5 ? 0.28 : -0.28);
            for (const direction of [-1, 1]) {
                vein([
                    [0, y, startZ],
                    [direction * width * 0.45, y + (endY - y) * 0.48, startZ - 0.035],
                    [direction * width * 0.94, endY, startZ - 0.06]
                ], 0xc3f7d0, 0.48, 0.008);
            }
        }

        leafGroup.rotation.z = -0.34;
    }
    makeLeaf();

    const scanGroup = new THREE.Group();
    leafGroup.add(scanGroup);
    const scanMaterial = new THREE.MeshBasicMaterial({
        color: 0x56cf91,
        transparent: true,
        opacity: 0.5,
        side: THREE.DoubleSide
    });
    for (let index = 0; index < 3; index += 1) {
        const ring = new THREE.Mesh(new THREE.TorusGeometry(1.36 + index * 0.22, 0.008, 5, 96), scanMaterial.clone());
        ring.rotation.x = index === 1 ? 0.24 : -0.16;
        ring.rotation.y = index * 0.43;
        scanGroup.add(ring);
    }

    const brainGroup = new THREE.Group();
    scene.add(brainGroup);

    const lobeMaterial = new THREE.MeshPhongMaterial({
        color: 0x68c995,
        emissive: 0x164c38,
        transparent: true,
        opacity: 0.17,
        shininess: 45
    });
    for (const side of [-1, 1]) {
        const lobe = new THREE.Mesh(new THREE.SphereGeometry(0.82, 24, 18), lobeMaterial);
        lobe.scale.set(0.73, 0.94, 0.56);
        lobe.position.set(side * 0.44, 0.02, 0);
        brainGroup.add(lobe);

        const wireframe = new THREE.Mesh(
            new THREE.SphereGeometry(0.82, 16, 12),
            new THREE.MeshBasicMaterial({ color: 0x5bc88b, transparent: true, opacity: 0.2, wireframe: true })
        );
        wireframe.scale.copy(lobe.scale);
        wireframe.position.copy(lobe.position);
        brainGroup.add(wireframe);
    }

    let seed = 193;
    function random() {
        seed = (seed * 16807) % 2147483647;
        return (seed - 1) / 2147483646;
    }

    const neuronPositions = [];
    for (let index = 0; index < 145; index += 1) {
        const side = random() > 0.5 ? 1 : -1;
        const theta = random() * Math.PI * 2;
        const radius = Math.sqrt(random());
        neuronPositions.push([
            side * 0.44 + Math.cos(theta) * radius * 0.52,
            Math.sin(theta) * radius * 0.72,
            (random() - 0.5) * 0.7
        ]);
    }

    const connectionVertices = [];
    for (let first = 0; first < neuronPositions.length; first += 1) {
        for (let second = first + 1; second < neuronPositions.length; second += 1) {
            const a = neuronPositions[first];
            const b = neuronPositions[second];
            const dx = a[0] - b[0];
            const dy = a[1] - b[1];
            const dz = a[2] - b[2];
            if (dx * dx + dy * dy + dz * dz < 0.24) {
                connectionVertices.push(...a, ...b);
            }
        }
    }

    const connectionGeometry = new THREE.BufferGeometry();
    connectionGeometry.setAttribute('position', new THREE.Float32BufferAttribute(connectionVertices, 3));
    brainGroup.add(new THREE.LineSegments(connectionGeometry, new THREE.LineBasicMaterial({
        color: 0x48b982,
        transparent: true,
        opacity: 0.34
    })));

    const neuronGeometry = new THREE.BufferGeometry();
    neuronGeometry.setAttribute('position', new THREE.Float32BufferAttribute(neuronPositions.flat(), 3));
    brainGroup.add(new THREE.Points(neuronGeometry, new THREE.PointsMaterial({
        color: 0xb4ffd0,
        size: 0.055,
        transparent: true,
        opacity: 0.95,
        sizeAttenuation: true
    })));

    const particles = [];
    const particlePositions = new Float32Array(150 * 3);
    for (let index = 0; index < 150; index += 1) {
        particles.push({
            x: (random() - 0.5) * 16,
            y: (random() - 0.5) * 8,
            z: (random() - 0.5) * 5,
            speed: 0.08 + random() * 0.18,
            phase: random() * Math.PI * 2
        });
        const point = particles[index];
        particlePositions[index * 3] = point.x;
        particlePositions[index * 3 + 1] = point.y;
        particlePositions[index * 3 + 2] = point.z;
    }
    const particleGeometry = new THREE.BufferGeometry();
    particleGeometry.setAttribute('position', new THREE.BufferAttribute(particlePositions, 3));
    scene.add(new THREE.Points(particleGeometry, new THREE.PointsMaterial({
        color: 0x54a977,
        size: 0.045,
        transparent: true,
        opacity: 0.56,
        sizeAttenuation: true
    })));

    const fieldGroup = new THREE.Group();
    scene.add(fieldGroup);
    for (let row = 0; row < 15; row += 1) {
        const y = -2.45 - row * 0.17;
        const curve = new THREE.QuadraticBezierCurve3(
            new THREE.Vector3(-10, y + 0.5, -1.8),
            new THREE.Vector3(0, y - 0.12, -1.8),
            new THREE.Vector3(10, y + 0.5, -1.8)
        );
        fieldGroup.add(new THREE.Line(
            new THREE.BufferGeometry().setFromPoints(curve.getPoints(48)),
            new THREE.LineBasicMaterial({ color: 0x63a978, transparent: true, opacity: 0.1 + (row / 15) * 0.07 })
        ));
    }

    const bladeGeometry = new THREE.BufferGeometry();
    bladeGeometry.setAttribute('position', new THREE.Float32BufferAttribute([
        0, 0, 0,
        -0.085, 0.38, 0,
        0, 0.82, 0.015,
        0.085, 0.38, 0
    ], 3));
    bladeGeometry.setIndex([0, 1, 2, 0, 2, 3]);
    bladeGeometry.computeVertexNormals();

    const cropMaterials = [
        new THREE.MeshBasicMaterial({ color: 0x73bc4d, side: THREE.DoubleSide, transparent: true, opacity: 0.74 }),
        new THREE.MeshBasicMaterial({ color: 0xa2d75f, side: THREE.DoubleSide, transparent: true, opacity: 0.64 }),
        new THREE.MeshBasicMaterial({ color: 0x3f9250, side: THREE.DoubleSide, transparent: true, opacity: 0.78 })
    ];
    const cropCount = 198;
    const cropMeshes = cropMaterials.map(material => new THREE.InstancedMesh(bladeGeometry, material, cropCount));
    const cropTransform = new THREE.Object3D();

    for (let index = 0; index < cropCount; index += 1) {
        const row = Math.floor(index / 22);
        const column = index % 22;
        const x = (column / 21 - 0.5) * 19 + (row % 2) * 0.18;
        const y = -2.08 - row * 0.19 + (random() - 0.5) * 0.08;
        const z = -1.65 - row * 0.12;
        const scale = 0.65 + row * 0.075 + random() * 0.25;
        const sway = (random() - 0.5) * 0.5;

        for (let blade = 0; blade < cropMeshes.length; blade += 1) {
            cropTransform.position.set(x, y, z + blade * 0.012);
            cropTransform.rotation.set(0, (random() - 0.5) * 0.28, sway + (blade - 1) * 0.34);
            cropTransform.scale.setScalar(scale);
            cropTransform.updateMatrix();
            cropMeshes[blade].setMatrixAt(index, cropTransform.matrix);
        }
    }

    cropMeshes.forEach(mesh => {
        mesh.instanceMatrix.needsUpdate = true;
        fieldGroup.add(mesh);
    });

    const pointer = { x: 0, y: 0 };
    const pointerTarget = { x: 0, y: 0 };
    let frameId = 0;
    let inView = true;
    let lastTime = 0;

    function resize() {
        const width = Math.max(fixedBackground ? window.innerWidth : host.clientWidth, 1);
        const height = Math.max(fixedBackground ? window.innerHeight : host.clientHeight, 1);
        const aspect = width / height;
        camera.aspect = aspect;
        camera.updateProjectionMatrix();
        renderer.setSize(width, height, false);

        const visibleWidth = 2 * camera.position.z * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * aspect;
        if (aspect < 0.82) {
            leafGroup.position.set(visibleWidth * 0.36, 1.82, -0.5);
            brainGroup.position.set(-visibleWidth * 0.34, -1.92, -0.9);
            leafGroup.scale.setScalar(0.78);
            brainGroup.scale.setScalar(0.72);
        } else {
            leafGroup.position.set(visibleWidth * 0.31, 0.05, -0.2);
            brainGroup.position.set(-visibleWidth * 0.3, 0.12, -0.55);
            leafGroup.scale.setScalar(1.38);
            brainGroup.scale.setScalar(1.08);
        }
        sun.position.x = -visibleWidth * 0.29;
        sunHalo.position.x = sun.position.x;
        renderer.render(scene, camera);
    }

    function renderFrame(time) {
        frameId = 0;
        const elapsed = time * 0.001;
        const delta = Math.min((time - (lastTime || time)) * 0.001, 0.05);
        lastTime = time;

        pointer.x += (pointerTarget.x - pointer.x) * 0.035;
        pointer.y += (pointerTarget.y - pointer.y) * 0.035;
        leafGroup.rotation.y = Math.sin(elapsed * 0.45) * 0.2 + pointer.x * 0.1;
        leafGroup.rotation.x = Math.cos(elapsed * 0.32) * 0.08 + pointer.y * 0.08;
        leafGroup.position.y = (camera.aspect < 0.82 ? 1.82 : 0.05) + Math.sin(elapsed * 0.7) * 0.12;
        brainGroup.rotation.y = Math.sin(elapsed * 0.3) * 0.18 + pointer.x * 0.06;
        brainGroup.rotation.x = pointer.y * 0.06;
        scanGroup.rotation.z = elapsed * 0.12;
        scanGroup.children.forEach((ring, index) => {
            ring.material.opacity = 0.22 + (Math.sin(elapsed * 1.5 + index) + 1) * 0.12;
        });
        sunHalo.material.opacity = 0.11 + (Math.sin(elapsed * 0.55) + 1) * 0.035;
        fieldGroup.position.y = Math.sin(elapsed * 0.18) * 0.035;

        for (let index = 0; index < particles.length; index += 1) {
            const point = particles[index];
            point.y += point.speed * delta;
            if (point.y > 4.5) point.y = -4.5;
            particlePositions[index * 3] = point.x + Math.sin(elapsed * 0.35 + point.phase) * 0.08;
            particlePositions[index * 3 + 1] = point.y;
        }
        particleGeometry.attributes.position.needsUpdate = true;
        renderer.render(scene, camera);
        if (!reducedMotion.matches && inView && !document.hidden) {
            frameId = window.requestAnimationFrame(renderFrame);
        }
    }

    function start() {
        if (!reducedMotion.matches && inView && !document.hidden && !frameId) {
            frameId = window.requestAnimationFrame(renderFrame);
        }
    }

    function stop() {
        if (frameId) {
            window.cancelAnimationFrame(frameId);
            frameId = 0;
        }
    }

    function updatePointer(event) {
        const bounds = fixedBackground
            ? { left: 0, top: 0, width: window.innerWidth, height: window.innerHeight }
            : sceneRoot.getBoundingClientRect();
        pointerTarget.x = ((event.clientX - bounds.left) / bounds.width - 0.5) * 2;
        pointerTarget.y = ((event.clientY - bounds.top) / bounds.height - 0.5) * -2;
    }

    sceneRoot.addEventListener('pointermove', updatePointer, { passive: true });
    sceneRoot.addEventListener('pointerleave', () => {
        pointerTarget.x = 0;
        pointerTarget.y = 0;
    });
    window.addEventListener('resize', resize, { passive: true });
    document.addEventListener('visibilitychange', () => {
        if (document.hidden) stop();
        else start();
    });
    reducedMotion.addEventListener('change', () => {
        if (reducedMotion.matches) {
            stop();
            renderer.render(scene, camera);
        } else {
            start();
        }
    });

    if (!fixedBackground && 'IntersectionObserver' in window) {
        new IntersectionObserver(entries => {
            inView = entries[0].isIntersecting;
            if (inView) start();
            else stop();
        }).observe(sceneRoot);
    }

    resize();
    start();
}
