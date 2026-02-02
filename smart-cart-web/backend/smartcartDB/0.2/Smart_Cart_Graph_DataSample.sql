-- 경로 정보 입력 (location_paths)
USE SMART_CART;
-- ==========================================
-- 1. 주차장 라인 (PARK-001 ~ PARK-010)
-- 옆 칸끼리 차례대로 연결
-- ==========================================

INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='PARK-001'), (SELECT location_id FROM locations WHERE location_code='PARK-002')),
((SELECT location_id FROM locations WHERE location_code='PARK-002'), (SELECT location_id FROM locations WHERE location_code='PARK-003')),
((SELECT location_id FROM locations WHERE location_code='PARK-003'), (SELECT location_id FROM locations WHERE location_code='PARK-004')),
((SELECT location_id FROM locations WHERE location_code='PARK-004'), (SELECT location_id FROM locations WHERE location_code='PARK-005')),
((SELECT location_id FROM locations WHERE location_code='PARK-005'), (SELECT location_id FROM locations WHERE location_code='PARK-006')),
((SELECT location_id FROM locations WHERE location_code='PARK-006'), (SELECT location_id FROM locations WHERE location_code='PARK-007')),
((SELECT location_id FROM locations WHERE location_code='PARK-007'), (SELECT location_id FROM locations WHERE location_code='PARK-008')),
((SELECT location_id FROM locations WHERE location_code='PARK-008'), (SELECT location_id FROM locations WHERE location_code='PARK-009')),
((SELECT location_id FROM locations WHERE location_code='PARK-009'), (SELECT location_id FROM locations WHERE location_code='PARK-010'));

-- ==========================================
-- 2. 진입로 연결
-- 주차장(PARK-001) <-> 출입구(GATE-001) <-> 보관소(STOR-001) <-> 매장입구(COR-001)
-- ==========================================

-- 주차장 끝(PARK-001)과 출입구 연결
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='PARK-001'), (SELECT location_id FROM locations WHERE location_code='GATE-001'));

-- 출입구와 카트 보관소 연결
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='GATE-001'), (SELECT location_id FROM locations WHERE location_code='STOR-001'));

-- 카트 보관소와 매장 진입점(좌하단 코너) 연결
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='STOR-001'), (SELECT location_id FROM locations WHERE location_code='COR-001'));

-- ==========================================
-- 3. 매장 내부 순환 (코너와 진열대 연결)
-- ==========================================

-- [하단 라인] 좌하 코너(COR-001) <-> 하단 중앙 진열대(SHELF-001) <-> 우하 코너(COR-004)
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='COR-001'), (SELECT location_id FROM locations WHERE location_code='SHELF-001')),
((SELECT location_id FROM locations WHERE location_code='SHELF-001'), (SELECT location_id FROM locations WHERE location_code='COR-004'));

-- [좌측 라인] 좌하 코너(COR-001) <-> 좌측 중앙 진열대(SHELF-002) <-> 좌상 코너(COR-002)
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='COR-001'), (SELECT location_id FROM locations WHERE location_code='SHELF-002')),
((SELECT location_id FROM locations WHERE location_code='SHELF-002'), (SELECT location_id FROM locations WHERE location_code='COR-002'));

-- [우측 라인] 우하 코너(COR-004) <-> 우측 중앙 진열대(SHELF-003) <-> 우상 코너(COR-003)
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='COR-004'), (SELECT location_id FROM locations WHERE location_code='SHELF-003')),
((SELECT location_id FROM locations WHERE location_code='SHELF-003'), (SELECT location_id FROM locations WHERE location_code='COR-003'));

-- [상단 라인] 좌상 코너(COR-002) <-> 상단좌(SHELF-004) <-> 상단우(SHELF-005) <-> 우상 코너(COR-003)
INSERT INTO location_paths (node1_id, node2_id) VALUES
((SELECT location_id FROM locations WHERE location_code='COR-002'), (SELECT location_id FROM locations WHERE location_code='SHELF-004')),
((SELECT location_id FROM locations WHERE location_code='SHELF-004'), (SELECT location_id FROM locations WHERE location_code='SHELF-005')),
((SELECT location_id FROM locations WHERE location_code='SHELF-005'), (SELECT location_id FROM locations WHERE location_code='COR-003'));