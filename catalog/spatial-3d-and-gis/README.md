# Spatial 3D World, GIS Tile Pyramids, LOD & Kinematics (`spatial-3d-and-gis`)

<div dir="rtl"><strong>دنیای سه‌بعدی، نقشه GIS، سطوح جزئیات LOD و کینماتیک</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>

> **Verified At (UTC):** `2026-12-30T11:10:13Z` · **Algorithms in Category:** `9` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)

| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`ALG-GIS-01`** | Offline Vector Tile Pyramid Indexer & On-Demand Zoom-20 Cache<br/>ایندکس هرم کاشی‌های برداری آفلاین تا بزرگنمایی زوم ۲۰ | [`map-api/index.js#L70-L78`](https://github.com/WORLD-OF-METARANG/map-api/blob/main/index.js#L70-L78) | `JavaScript` | `O(1)` / `O(T)` | 🔒 Locked | ✅ covered | `41eef5f24a3223ee` |
| **`ALG-GIS-02`** | WebGL Vector Map & 3D FBX Landmark Layer Compositor<br/>ترکیب‌کننده نقشه برداری WebGL و لایه مدل‌های سه‌بعدی FBX | [`map-web/src/main.js#L161-L314`](https://github.com/WORLD-OF-METARANG/map-web/blob/main/src/main.js#L161-L314) | `JavaScript` | `O(M)` / `O(M)` | 🔓 Tracked | ✅ covered | `88d4c5dfc5943f39` |
| **`ALG-GIS-03`** | National Sovereign GeoJSON Parcel & Floor Polygon Topology<br/>توپولوژی چندضلعی‌های جغرافیایی املاک و طبقات در GeoJSON | [`geo-maps/Earh/AryanaIsland/Airport/airport.geojson#L2-L4`](https://github.com/WORLD-OF-METARANG/geo-maps/blob/main/Earh/AryanaIsland/Airport/airport.geojson#L2-L4) | `GeoJSON` | `O(V)` / `O(V)` | 🔓 Tracked | ✅ covered | `9d092fa75f9f401d` |
| **`ALG-GIS-04`** | 3D Asset Polygon, Mesh, Texture & 7-Tier KTX2 LOD Budget Analyzer<br/>تحلیلگر بودجه چندضلعی، بافت و سطوح ۷گانه KTX2 LOD مدل‌های سه‌بعدی | [`assets-3d-models/scripts/analyze_3d_model.py#L101-L117`](https://github.com/WORLD-OF-METARANG/assets-3d-models/blob/main/scripts/analyze_3d_model.py#L101-L117) | `Python` | `O(V + F)` / `O(V)` | 🔒 Locked | ✅ covered | `f7138c95979bf73d` |
| **`ALG-GIS-05`** | Unity 6 Avatar Spawn & Spatial Respawn Point Selector<br/>الگوریتم انتخاب نقطه تولد و بازتولد مکانی آواتار در یونیتی ۶ | [`world-3d-client/Assets/Script/Extentions/Avatar Spawn/Meta_SpawnManager.cs#L5-L80`](https://github.com/WORLD-OF-METARANG/world-3d-client/blob/main/Assets/Script/Extentions/Avatar%20Spawn/Meta_SpawnManager.cs#L5-L80) | `C#` | `O(S)` / `O(S)` | 🔓 Tracked | ✅ covered | `13edc6ca4ce9eb9d` |
| **`ALG-GIS-06`** | Unity 6 Dual-Plane Spatial Audio Attenuation Controller<br/>کنترلر تضعیف صوتی فضایی دوصفحه‌ای آواتار در دنیای سه‌بعدی | [`world-3d-client/Assets/Script/Extentions/Player Audio/Meta_PlayerAudioController.cs#L14-L59`](https://github.com/WORLD-OF-METARANG/world-3d-client/blob/main/Assets/Script/Extentions/Player%20Audio/Meta_PlayerAudioController.cs#L14-L59) | `C#` | `O(1)` / `O(1)` | 🔓 Tracked | ✅ covered | `fbde1cd12190fdc1` |
| **`ALG-GIS-07`** | Unity 6 Vehicle Kinematics & Dynamic Spawn Orchestrator<br/>کینماتیک وسایل نقلیه و کنترلر احضار پویا در دنیای سه‌بعدی | [`world-3d-client/Assets/Script/Extentions/Object Spawn/Meta_VehicleSpawnController.cs#L286-L534`](https://github.com/WORLD-OF-METARANG/world-3d-client/blob/main/Assets/Script/Extentions/Object%20Spawn/Meta_VehicleSpawnController.cs#L286-L534) | `C#` | `O(1)` / `O(1)` | 🔓 Tracked | ✅ covered | `1ac354eb215fbbb7` |
| **`ALG-GIS-08`** | Weighted Zone-Aware Dedicated Game Server Allocator<br/>تخصیص‌دهنده وزن‌دار سرورهای اختصاصی بازی بر اساس ناحیه | [`world-3d-server/server/src/gameServerControl/allocation/gameServerAllocator.js#L36-L40`](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/server/src/gameServerControl/allocation/gameServerAllocator.js#L36-L40) | `JavaScript` | `O(N)` / `O(N)` | 🔒 Locked | ✅ covered | `98e59bf9b9b7eb56` |
| **`ALG-GIS-09`** | Interactive React Spatial Parcel Polygon Selector<br/>انتخابگر تعاملی چندضلعی‌های نقشه املاک در React | [`app-reactjs/src/layouts/map/MapPolygons.jsx#L67-L310`](https://github.com/WORLD-OF-METARANG/app-reactjs/blob/main/src/layouts/map/MapPolygons.jsx#L67-L310) | `JavaScript` | `O(P)` / `O(P)` | 🔓 Tracked | ✅ covered | `3a55113464e574c7` |

## Mathematical & Logical Invariants

### `ALG-GIS-01` — Offline Vector Tile Pyramid Indexer & On-Demand Zoom-20 Cache
- **Source:** [`map-api/index.js#L70-L78`](https://github.com/WORLD-OF-METARANG/map-api/blob/main/index.js#L70-L78) (`downloadTile`)
- **SHA-256 AST Fingerprint:** `41eef5f24a3223eedd5e194a6bca4d1c8fb1ae966d56293010e15d8f08727b89`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Indexes vector tiles deterministically by (zoom, x, y) up to zoom 20 with reconnect backoff on DB drops.

### `ALG-GIS-02` — WebGL Vector Map & 3D FBX Landmark Layer Compositor
- **Source:** [`map-web/src/main.js#L161-L314`](https://github.com/WORLD-OF-METARANG/map-web/blob/main/src/main.js#L161-L314) (`createFbxLayer`)
- **SHA-256 AST Fingerprint:** `88d4c5dfc5943f396a149603aa58d675f1a71798c920d6243851ac61193d1407`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Projects geodetic (lon, lat, alt) coordinates onto WebGL Mercator world matrices for 3D landmarks.

### `ALG-GIS-03` — National Sovereign GeoJSON Parcel & Floor Polygon Topology
- **Source:** [`geo-maps/Earh/AryanaIsland/Airport/airport.geojson#L2-L4`](https://github.com/WORLD-OF-METARANG/geo-maps/blob/main/Earh/AryanaIsland/Airport/airport.geojson#L2-L4) (`FeatureCollection`)
- **SHA-256 AST Fingerprint:** `9d092fa75f9f401dcdbafc33aba82c8e5ea419335b244411135026aca7ba311e`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** All spatial parcel rings conform to RFC 7946 GeoJSON WGS84 coordinate bounds.

### `ALG-GIS-04` — 3D Asset Polygon, Mesh, Texture & 7-Tier KTX2 LOD Budget Analyzer
- **Source:** [`assets-3d-models/scripts/analyze_3d_model.py#L101-L117`](https://github.com/WORLD-OF-METARANG/assets-3d-models/blob/main/scripts/analyze_3d_model.py#L101-L117) (`parse_texture_specs`)
- **SHA-256 AST Fingerprint:** `f7138c95979bf73d59996e2e4a7847e9cd3c31ca61a2caf52e94d5db6459f2a8`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Validates mesh triangle counts, texture resolutions, and VRAM budgets before catalog publication.

### `ALG-GIS-05` — Unity 6 Avatar Spawn & Spatial Respawn Point Selector
- **Source:** [`world-3d-client/Assets/Script/Extentions/Avatar Spawn/Meta_SpawnManager.cs#L5-L80`](https://github.com/WORLD-OF-METARANG/world-3d-client/blob/main/Assets/Script/Extentions/Avatar%20Spawn/Meta_SpawnManager.cs#L5-L80) (`class Meta_SpawnManager`)
- **SHA-256 AST Fingerprint:** `13edc6ca4ce9eb9d7ec07cfe8d04e85d6d7c8940f8fb32e5e871824d4f1abd1b`
- **Test Coverage:** `covered` (`Assets/Scripts/Network_A/Tests/Auth.meta`, `Assets/Scripts/Network_A/Tests/Auth/AuthInputLengthValidator.cs`, `Assets/Scripts/Network_A/Tests/Auth/AuthInputLengthValidator.cs.meta`, `core-algorithms/tests/test_had_e_tasar_and_spatial_proofs.py`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Prevents avatar collision overlap during spawn/respawn across networked Unity 6 scenes.

### `ALG-GIS-06` — Unity 6 Dual-Plane Spatial Audio Attenuation Controller
- **Source:** [`world-3d-client/Assets/Script/Extentions/Player Audio/Meta_PlayerAudioController.cs#L14-L59`](https://github.com/WORLD-OF-METARANG/world-3d-client/blob/main/Assets/Script/Extentions/Player%20Audio/Meta_PlayerAudioController.cs#L14-L59) (`class Meta_PlayerAudioController`)
- **SHA-256 AST Fingerprint:** `fbde1cd12190fdc108da98679cf3a0e1298610bf0b59a5865d098784e1e92a06`
- **Test Coverage:** `covered` (`Assets/Scripts/Network_A/Tests/Auth.meta`, `Assets/Scripts/Network_A/Tests/Auth/AuthInputLengthValidator.cs`, `Assets/Scripts/Network_A/Tests/Auth/AuthInputLengthValidator.cs.meta`, `core-algorithms/tests/test_had_e_tasar_and_spatial_proofs.py`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Modulates footstep and spatial audio playback cleanly based on movement state and distance attenuation.

### `ALG-GIS-07` — Unity 6 Vehicle Kinematics & Dynamic Spawn Orchestrator
- **Source:** [`world-3d-client/Assets/Script/Extentions/Object Spawn/Meta_VehicleSpawnController.cs#L286-L534`](https://github.com/WORLD-OF-METARANG/world-3d-client/blob/main/Assets/Script/Extentions/Object%20Spawn/Meta_VehicleSpawnController.cs#L286-L534) (`Meta_VehicleSpawnController`)
- **SHA-256 AST Fingerprint:** `1ac354eb215fbbb7ced64516d5863fca876991c99d5e810884efbcb6e3859886`
- **Test Coverage:** `covered` (`Assets/Scripts/Network_A/Tests/Auth.meta`, `Assets/Scripts/Network_A/Tests/Auth/AuthInputLengthValidator.cs`, `Assets/Scripts/Network_A/Tests/Auth/AuthInputLengthValidator.cs.meta`, `core-algorithms/tests/test_had_e_tasar_and_spatial_proofs.py`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Validates ground clearance and ownership bounds before instantiating networked vehicles.

### `ALG-GIS-08` — Weighted Zone-Aware Dedicated Game Server Allocator
- **Source:** [`world-3d-server/server/src/gameServerControl/allocation/gameServerAllocator.js#L36-L40`](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/server/src/gameServerControl/allocation/gameServerAllocator.js#L36-L40) (`getAssignedRooms`)
- **SHA-256 AST Fingerprint:** `98e59bf9b9b7eb5641ee5417105fcada99f28ff23627460f47383ca24c849f96`
- **Test Coverage:** `covered` (`server/src/realTime/test/README_REALTIME_SMOKE.md`, `server/src/realTime/test/realtimeLoginConnectHold.js`, `server/src/realTime/test/realtimeLoginConnectHold_AutoRegister.js`, `core-algorithms/tests/test_had_e_tasar_and_spatial_proofs.py`)
- **Invariant:** Selects lowest-load healthy dedicated game server matching target zone weight and room capacity.

### `ALG-GIS-09` — Interactive React Spatial Parcel Polygon Selector
- **Source:** [`app-reactjs/src/layouts/map/MapPolygons.jsx#L67-L310`](https://github.com/WORLD-OF-METARANG/app-reactjs/blob/main/src/layouts/map/MapPolygons.jsx#L67-L310) (`MapPolygons`)
- **SHA-256 AST Fingerprint:** `3a55113464e574c7a5a2ca2830faed524ee83d85bdf2fb3de9a906affaa9c169`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Renders viewport-bounded GeoJSON land polygons with deterministic ownership color state.
