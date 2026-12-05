import heapq
import time
import tracemalloc
from collections import defaultdict

# ==============================================================================
# 1. INISIALISASI GRAF
# ==============================================================================
graf_raw = defaultdict(lambda: defaultdict(list))

def tambah_jalur(asal, tujuan, jarak, koridor, dua_arah=True):
    graf_raw[asal][tujuan].append((jarak, koridor))
    if dua_arah:
        graf_raw[tujuan][asal].append((jarak, koridor))

# Koridor 1 (Barat -> Timur)
tambah_jalur('Colomadu', 'Kartasura', 2.5, 'K1')
tambah_jalur('Kartasura', 'Kerten', 5.5, 'K1')
tambah_jalur('Kerten', 'Gendengan', 2.0, 'K1')
tambah_jalur('Gendengan', 'Sriwedari', 0.9, 'K1')
tambah_jalur('Sriwedari', 'Ngapeman', 0.3, 'K1')
tambah_jalur('Ngapeman', 'Ngarsopuro', 0.7, 'K1')
tambah_jalur('Ngarsopuro', 'Nonongan', 0.3, 'K1')
tambah_jalur('Nonongan', 'Gladag', 0.4, 'K1')
tambah_jalur('Gladag', 'Panggung', 2.0, 'K1')
tambah_jalur('Panggung', 'Cembengan', 1.2, 'K1')
tambah_jalur('Cembengan', 'Solo Safari', 1.4, 'K1')
tambah_jalur('Solo Safari', 'Terminal Palur', 1.7, 'K1')

# Koridor 2
tambah_jalur('Terminal Palur', 'Solo Safari', 1.7, 'K2')
tambah_jalur('Solo Safari', 'Cembengan', 1.4, 'K2')
tambah_jalur('Cembengan', 'Panggung', 1.2, 'K2')
tambah_jalur('Panggung', 'Stasiun Balapan', 1.8, 'K2')
tambah_jalur('Stasiun Balapan', 'Monumen Pers', 1.1, 'K2')
tambah_jalur('Monumen Pers', 'Kota Barat', 1.7, 'K2', dua_arah=False)
tambah_jalur('Kota Barat', 'Gendengan', 0.5, 'K2', dua_arah=False)
tambah_jalur('Gendengan', 'Kerten', 2.0, 'K2')

# Barat ke timur
tambah_jalur('Kerten', 'Fajar Indah', 4.0, 'K2', dua_arah=False)
tambah_jalur('Fajar Indah', 'Manahan', 1.9, 'K2', dua_arah=False)
tambah_jalur('Manahan', 'Kerten', 2.0, 'K2', dua_arah=False)
tambah_jalur('Gendengan', 'Monumen Pers', 1.5, 'K2', dua_arah=False)

# Koridor 3
tambah_jalur('Cembengan', 'Panggung', 1.2, 'K3')
tambah_jalur('Panggung', 'Gladag', 2.0, 'K3')
tambah_jalur('Gladag', 'Pasar Klewer', 1.2, 'K3', dua_arah=False)
tambah_jalur('Pasar Klewer', 'Singosaren', 0.8, 'K3', dua_arah=False)
tambah_jalur('Singosaren', 'Baron', 1.6, 'K3', dua_arah=False)
tambah_jalur('Baron', 'Kartasura', 7.5, 'K3')
tambah_jalur('Kartasura', 'Colomadu', 2.5, 'K3')
tambah_jalur('Baron', 'Gemblegan', 2.7, 'K3', dua_arah=False)
tambah_jalur('Gemblegan', 'Gladag', 1.7, 'K3', dua_arah=False)

# Koridor 4 (Barat -> Timur)
tambah_jalur('Colomadu', 'De Tjolomadoe', 0.4, 'K4')
tambah_jalur('De Tjolomadoe', 'Fajar Indah', 5.0, 'K4')
tambah_jalur('Fajar Indah', 'Manahan', 1.9, 'K4')
tambah_jalur('Manahan', 'Girimulyo', 0.5, 'K4')
tambah_jalur('Girimulyo', 'Balekambang', 0.5, 'K4')
tambah_jalur('Balekambang', 'Masjid Zayed', 3.3, 'K4')
tambah_jalur('Masjid Zayed', 'Cembengan', 2.5, 'K4')
tambah_jalur('Cembengan', 'UNS', 1.3, 'K4')
tambah_jalur('UNS', 'Terminal Palur', 3.2, 'K4')

# Koridor 6 (Barat -> Timur / Pusat Kota)
tambah_jalur('Colomadu', 'Pasar Colomadu', 0.3, 'K6')
tambah_jalur('Pasar Colomadu', 'Manahan', 9.5, 'K6')
tambah_jalur('Manahan', 'Kota Barat', 0.8, 'K6')
tambah_jalur('Kota Barat', 'Sriwedari', 0.8, 'K6')
tambah_jalur('Sriwedari', 'Ngapeman', 0.3, 'K6')
tambah_jalur('Ngapeman', 'Ngarsopuro', 0.7, 'K6')
tambah_jalur('Ngarsopuro', 'Nonongan', 0.3, 'K6')

START = "Stasiun Balapan"
DESTS = [
    "Pracimasana", "Danar Hadi", "Balekambang",
    "Museum Keraton", "Masjid Zayed", "Tumurun Museum",
    "De Tjolomadoe", "Pasar Klewer", "Solo Safari"
]

SNAP_WISATA = {
    "Pracimasana": "Monumen Pers",
    "Danar Hadi": "Ngapeman",
    "Museum Keraton": "Pasar Klewer",
    "Tumurun Museum": "Ngapeman",
}

N_REPEAT = 10

# ==============================================================================
# 2. PENYUSUNAN ID SIMPUL & ADJACENCY LIST
# ==============================================================================
def bangun_graf():
    ids = {START: "v0"}
    for i, d in enumerate(DESTS, 1):
        ids[d] = f"v{i}"

    k = 10
    for u in graf_raw:
        if u not in ids:
            ids[u] = f"v{k}"
            k += 1
        for v in graf_raw[u]:
            if v not in ids:
                ids[v] = f"v{k}"
                k += 1

    snap_ids = {ids[w]: ids[h] for w, h in SNAP_WISATA.items()}

    names = {}
    for nama, vid in ids.items():
        if nama in SNAP_WISATA:
            names[vid] = f"{nama} (ditetapkan sebagai {SNAP_WISATA[nama]})"
        else:
            names[vid] = nama
    names = dict(sorted(names.items(), key=lambda kv: int(kv[0][1:])))

    best_w = {}
    for u, tetangga_dict in graf_raw.items():
        u_id = ids[u]
        for v, daftar in tetangga_dict.items():
            v_id = ids[v]
            key = (u_id, v_id)
            for jarak, _ in daftar:
                if jarak < best_w.get(key, float("inf")):
                    best_w[key] = jarak

    adj = defaultdict(list)
    for (u, v), w in best_w.items():
        adj[u].append((v, w))

    return names, adj, snap_ids

# ==============================================================================
# 3. ALGORITMA DIJKSTRA & GREEDY
# ==============================================================================
def dijkstra(adj, src, dst):
    dist = {src: 0.0}
    pred = {}
    heap = [(0.0, src)]
    settled = set()

    while heap:
        d, u = heapq.heappop(heap)
        if u in settled:
            continue
        settled.add(u)
        if u == dst:
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                pred[v] = u
                heapq.heappush(heap, (nd, v))

    if dst not in dist:
        return None, None

    path = [dst]
    while path[-1] != src:
        path.append(pred[path[-1]])
    return path[::-1], round(dist[dst], 2)


def greedy_naive(adj, src, dst):
    path = [src]
    visited = {src}
    total = 0.0
    u = src

    while u != dst:
        kandidat = [(w, v) for v, w in adj[u] if v not in visited]
        if not kandidat:
            return path, None
        w, v = min(kandidat)
        path.append(v)
        visited.add(v)
        total += w
        u = v

    return path, round(total, 2)


def bench(fn, adj, src, dst, n=N_REPEAT):
    times = []
    for _ in range(n):
        t0 = time.perf_counter()
        fn(adj, src, dst)
        times.append(time.perf_counter() - t0)

    mems = []
    for _ in range(n):
        tracemalloc.start()
        before, _ = tracemalloc.get_traced_memory()
        tracemalloc.reset_peak()
        fn(adj, src, dst)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        mems.append(peak - before)

    return sum(times) / n, sum(mems) / n

# ==============================================================================
# 4. EKSEKUSI & OUTPUT KE TERMINAL
# ==============================================================================
def main():
    names, adj, snap_ids = bangun_graf()
    src = "v0"
    targets = [f"v{i}" for i in range(1, len(DESTS) + 1)]

    print("=== DAFTAR SIMPUL ===")
    for vid, nama in names.items():
        print(f"  {vid}: {nama}")

    print("\n=== HASIL RUTE & JARAK ===")
    print(f"{'Tujuan':<10} {'D_Dijk':>7} {'D_Grdy':>7} {'E (%)':>8} {'Status':<15} {'Rute Dijkstra':<34} {'Rute Greedy'}")

    kinerja = []
    for t in targets:
        target_node = snap_ids.get(t, t)
        pg, dg = greedy_naive(adj, src, target_node)
        pd, dd = dijkstra(adj, src, target_node)
        td, md = bench(dijkstra, adj, src, target_node)
        tg, mg = bench(greedy_naive, adj, src, target_node)

        if dg is None:
            e_str = "-"
            dg_str = "-"
            status = "Gagal (buntu)"
        else:
            e_val = (dg - dd) / dd * 100
            e_str = f"{e_val:.2f}"
            dg_str = f"{dg:.2f}"
            status = "Optimal" if abs(dg - dd) < 1e-9 else "Tidak optimal"

        t_label = f"{t}->{target_node}" if t != target_node else t
        rute_d = " -> ".join(pd) if pd else "-"
        rute_g = " -> ".join(pg) if pg else "-"

        print(f"{t_label:<10} {dd:>7.2f} {dg_str:>7} {e_str:>8} {status:<15} {rute_d:<34} {rute_g}")
        kinerja.append((t_label, td * 1e6, tg * 1e6, md / 1024, mg / 1024))

    print("\n=== KINERJA (RATA-RATA 10x) ===")
    print(f"{'Tujuan':<10} {'T_Dijk (µs)':>12} {'T_Grdy (µs)':>12} {'M_Dijk (KiB)':>13} {'M_Grdy (KiB)':>13}")
    for label, td_us, tg_us, md_kib, mg_kib in kinerja:
        print(f"{label:<10} {td_us:>12.1f} {tg_us:>12.1f} {md_kib:>13.2f} {mg_kib:>13.2f}")

if __name__ == "__main__":
    main()