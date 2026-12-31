/*
 * explore/verification/verify_inverted_covering_c.c
 *
 * Exact 128-bit integer verification of Primitive III (Unified Affine-Line Covering):
 *   T^L(x_0 + A*n) = T^s(z_0 + B*n),  0 < z_0 < x_0,  B <= A  (n >= 0)
 *
 * Zero floats, zero external libraries. Verifies:
 *   1. Exact reverse expanding-word sieve V_K through K = 14 (mod 3^14 = 4,782,969)
 *      + exact identity with the L = 0 unified affine-line tree through K = 6;
 *   2. Exact forward uncrossed + pure-dyadic coalescence U_L through L = 18;
 *   3. Exact exhaustive inverted affine-line mixed-prime coalescence across the full
 *      escalating ladder from U_7 x V_4 (mod 10,368) up to U_18 x V_14 (mod 1,253,826,625,536)
 *      Check the strict inequalities on every witness and replay three maps on a sample.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;
typedef __int128 i128;

#define K_MAX 14
#define MAX_POW3 4782969ULL  /* 3^14 */
#define MAX_S_CAP 46

static uint64_t POW2[64];
static uint64_t POW3[41];
static int BEATTY_JUMP[K_MAX + 1];

static uint8_t *REV_EXCL[K_MAX + 1];
static uint32_t *VK_COUNTS[K_MAX + 1];

static inline int bit_len_u64(uint64_t x) {
    int n = 0;
    while (x > 0) { x >>= 1; n++; }
    return n;
}

static inline i128 T_q(i128 x, i128 q) {
    return (x & 1) ? ((3 * x + q) / 2) : (x / 2);
}

static inline i128 G_map(i128 x) {
    return (x & 1) ? ((x - 1) / 2) : ((3 * x) / 2);
}

static void init_powers(void) {
    POW2[0] = 1;
    for (int i = 1; i < 64; i++) POW2[i] = POW2[i - 1] << 1;
    POW3[0] = 1;
    for (int i = 1; i < 41; i++) POW3[i] = POW3[i - 1] * 3ULL;
    BEATTY_JUMP[0] = 0;
    for (int h = 1; h <= K_MAX; h++) {
        BEATTY_JUMP[h] = (bit_len_u64(POW3[h]) - 1) - (bit_len_u64(POW3[h - 1]) - 1);
    }
}

/* Exact mod-3^k reverse expanding-word sieve DP (division-free inner loop) */
static void build_reverse_sieve(int K_max) {
    REV_EXCL[0] = (uint8_t *)calloc(1, 1);
    for (int k = 1; k <= K_max; k++) {
        uint64_t M = POW3[k];
        uint64_t Mprev = POW3[k - 1];
        REV_EXCL[k] = (uint8_t *)calloc(M, 1);
        for (uint64_t r = 0; r < Mprev; r++) {
            if (REV_EXCL[k - 1][r]) {
                REV_EXCL[k][r] = 1;
                REV_EXCL[k][r + Mprev] = 1;
                REV_EXCL[k][r + 2 * Mprev] = 1;
            }
        }
        int L_max = bit_len_u64(M) - 1;
        uint32_t *cur = (uint32_t *)calloc(M, sizeof(uint32_t));
        uint32_t *nxt = (uint32_t *)calloc(M, sizeof(uint32_t));
        uint32_t all_bits = (1U << (k + 1)) - 1U;
        cur[0] = 1U;
        for (int step = 0; step < L_max; step++) {
            memset(nxt, 0, M * sizeof(uint32_t));
            for (uint64_t v = 0; v < M; v++) {
                uint32_t m = cur[v];
                if (!m) continue;
                uint64_t ve = (v & 1ULL) ? ((v + M) >> 1) : (v >> 1);
                nxt[ve] |= m;
                uint32_t mo = (m << 1) & all_bits;
                if (mo) {
                    uint64_t u = 3ULL * v + 1ULL;
                    if (u >= 2ULL * M) u -= 2ULL * M;
                    if (u >= M) u -= M;
                    uint64_t vo = (u & 1ULL) ? ((u + M) >> 1) : (u >> 1);
                    nxt[vo] |= mo;
                }
            }
            uint32_t *tmp = cur; cur = nxt; nxt = tmp;
        }
        uint32_t k_bit = 1U << k;
        for (uint64_t v = 0; v < M; v++) {
            if (cur[v] & k_bit) REV_EXCL[k][v] = 1;
        }
        free(cur);
        free(nxt);
    }
}

static void build_vk_counts(int K) {
    for (int h = 0; h <= K; h++) {
        if (VK_COUNTS[h]) { free(VK_COUNTS[h]); VK_COUNTS[h] = NULL; }
    }
    uint64_t MK = POW3[K];
    VK_COUNTS[K] = (uint32_t *)malloc(MK * sizeof(uint32_t));
    for (uint64_t r = 0; r < MK; r++) VK_COUNTS[K][r] = REV_EXCL[K][r] ? 0U : 1U;
    for (int h = K - 1; h >= 0; h--) {
        uint64_t Mh = POW3[h];
        VK_COUNTS[h] = (uint32_t *)malloc(Mh * sizeof(uint32_t));
        for (uint64_t r = 0; r < Mh; r++) {
            VK_COUNTS[h][r] = VK_COUNTS[h + 1][r]
                            + VK_COUNTS[h + 1][r + Mh]
                            + VK_COUNTS[h + 1][r + 2 * Mh];
        }
    }
}

/* Verify L = 0 unified affine-line tree reproduces V_K identically for K = 1..6 */
typedef struct {
    int s, h, m_rem;
    uint64_t x0, A, z0, B;
} Frame;

static void verify_L0_unified_tree(int K_chk) {
    uint64_t MK = POW3[K_chk];
    int max_s = bit_len_u64(MK) - 1;
    uint8_t *excl = (uint8_t *)calloc(MK, 1);
    Frame stack[256];
    int top = 0;
    stack[top++] = (Frame){0, 0, 0, 0, 1, 0, 1};
    while (top > 0) {
        Frame f = stack[--top];
        if (f.h >= 1 && f.B < f.A && f.z0 > 0 && f.z0 < f.x0) {
            uint64_t step = POW3[f.h];
            for (uint64_t val = f.x0 % step; val < MK; val += step) excl[val] = 1;
            continue;
        }
        if (f.s == max_s) continue;
        int rem_s = max_s - f.s;
        int max_odds = (rem_s < (K_chk - f.h)) ? rem_s : (K_chk - f.h);
        if ((u128)f.B * POW2[max_odds] >= (u128)f.A * POW3[max_odds]) continue;
        int mo_e = ((rem_s - 1) < (K_chk - f.h)) ? (rem_s - 1) : (K_chk - f.h);
        if ((u128)(2ULL * f.B) * POW2[mo_e] < (u128)f.A * POW3[mo_e]) {
            stack[top++] = (Frame){f.s + 1, f.h, 0, f.x0, f.A, 2ULL * f.z0, 2ULL * f.B};
        }
        if (f.h < K_chk) {
            uint64_t r = ((2ULL + 3ULL - (f.z0 % 3ULL)) * (f.B % 3ULL)) % 3ULL;
            uint64_t nz = (2ULL * (f.z0 + f.B * r) - 1ULL) / 3ULL;
            if (nz > 0) {
                stack[top++] = (Frame){f.s + 1, f.h + 1, 0, f.x0 + f.A * r, 3ULL * f.A, nz, 2ULL * f.B};
            }
        }
    }
    for (uint64_t r = 0; r < MK; r++) {
        if (excl[r] != REV_EXCL[K_chk][r]) {
            fprintf(stderr, "FAIL L=0 unified tree mismatch at K=%d r=%llu\n", K_chk, (unsigned long long)r);
            exit(1);
        }
    }
    free(excl);
}

/* Forward uncrossed classes mod 2^L surviving pure-dyadic (h = 0, s <= L) coalescence */
typedef struct {
    uint64_t u;
    int ka;
    uint64_t v;
} FwdSurv;

static int pure_dyadic_killed(uint64_t u, int ka, uint64_t v, int L) {
    uint64_t W = POW2[L];
    typedef struct { int s, m_rem; uint64_t val; } Node0;
    Node0 stack[256];
    int top = 0;
    stack[top++] = (Node0){0, ka, v};
    while (top > 0) {
        Node0 n = stack[--top];
        u128 slope = (u128)POW2[n.s] * POW3[n.m_rem];
        if (n.s > 0 && slope <= (u128)W && n.val > 0 && n.val < u) return 1;
        if (n.s == L) continue;
        int rem = L - n.s;
        int mo = (rem < n.m_rem) ? rem : n.m_rem;
        if (slope * POW2[mo] > (u128)W * POW3[mo]) continue;
        int mo_e = ((rem - 1) < n.m_rem) ? (rem - 1) : n.m_rem;
        if ((slope * 2ULL) * POW2[mo_e] <= (u128)W * POW3[mo_e]) {
            stack[top++] = (Node0){n.s + 1, n.m_rem, 2ULL * n.val};
        }
        if (n.m_rem >= 1 && ((2ULL * n.val - 1ULL) % 3ULL == 0)) {
            uint64_t nv = (2ULL * n.val - 1ULL) / 3ULL;
            if (nv > 0) stack[top++] = (Node0){n.s + 1, n.m_rem - 1, nv};
        }
    }
    return 0;
}

static int compute_forward_survivors(int L, FwdSurv **out, int *unc_out) {
    uint64_t W = POW2[L];
    int cap = 1024, cnt = 0, unc = 0;
    FwdSurv *arr = (FwdSurv *)malloc(cap * sizeof(FwdSurv));
    for (uint64_t u = 1; u < W; u += 2) {
        uint64_t x = u;
        int ka = 0, ok = 1;
        for (int j = 1; j <= L; j++) {
            if (x & 1ULL) { x = (3ULL * x + 1ULL) >> 1; ka++; }
            else { x >>= 1; }
            if (POW2[j] > POW3[ka]) { ok = 0; break; }
        }
        if (!ok) continue;
        unc++;
        if (!pure_dyadic_killed(u, ka, x, L)) {
            if (cnt == cap) { cap *= 2; arr = (FwdSurv *)realloc(arr, cap * sizeof(FwdSurv)); }
            arr[cnt++] = (FwdSurv){u, ka, x};
        }
    }
    *out = arr;
    *unc_out = unc;
    return cnt;
}

/* Dynamic list of killed (h, rh) for one u_a */
typedef struct { uint32_t rh; } KillItem;
typedef struct {
    KillItem *items;
    int len, cap;
} KillBucket;

static void kb_push(KillBucket *kb, uint32_t rh) {
    if (kb->len == kb->cap) {
        kb->cap = kb->cap ? kb->cap * 2 : 64;
        kb->items = (KillItem *)realloc(kb->items, kb->cap * sizeof(KillItem));
    }
    kb->items[kb->len++] = (KillItem){rh};
}

typedef struct {
    int L, K, n_unc, n_fwd;
    uint64_t crt_surv, extra_killed, rem_after, total_mod;
    uint64_t at_depth[K_MAX + 1], overlap_next;
    uint64_t triple_verified, gneg_le0_seen, beatty_jump1_kills;
} RunRes;

static RunRes run_inverted_level(int L, int K, int next_k) {
    build_vk_counts(K);
    uint64_t W = POW2[L];
    uint64_t MK = POW3[K];
    int max_s = L + bit_len_u64(MK) - 1;
    FwdSurv *surv_fwd = NULL;
    int n_unc = 0;
    int n_fwd = compute_forward_survivors(L, &surv_fwd, &n_unc);
    uint64_t crt_surv = (uint64_t)n_fwd * (uint64_t)VK_COUNTS[0][0];

    /* Flat mark arrays for exact O(h) antichain deduplication per u_a */
    uint8_t *mark[K_MAX + 1];
    KillBucket buckets[K_MAX + 1];
    for (int h = 0; h <= K; h++) {
        mark[h] = (uint8_t *)calloc(POW3[h], 1);
        buckets[h] = (KillBucket){NULL, 0, 0};
    }

    RunRes res = {0};
    uint64_t total_killed = 0;
    uint64_t triple_verified = 0;
    uint64_t gneg_le0_seen = 0;
    uint64_t beatty_jump1_kills = 0;

    /* Test the old marks directly against ternary children lost only
     * at the finer depth. The parent can already be excluded by a merge. */
    uint32_t *lost = NULL;
    size_t losses = 0;
    if (next_k > K) {
        lost = malloc(POW3[next_k] * sizeof(*lost));
        if (!lost) { perror("reverse comparison"); exit(1); }
        for (uint64_t t=0; t<POW3[next_k]; ++t)
            if (REV_EXCL[next_k][t] && !REV_EXCL[K][t%MK])
                lost[losses++] = (uint32_t)(t%MK);
    }
    Frame *stack = (Frame *)malloc(4096 * sizeof(Frame));

    for (int idx = 0; idx < n_fwd; idx++) {
        uint64_t u_a = surv_fwd[idx].u;
        int ka = surv_fwd[idx].ka;
        uint64_t v_a = surv_fwd[idx].v;

        for (int h = 1; h <= K; h++) buckets[h].len = 0;

        int top = 0;
        stack[top++] = (Frame){0, 0, ka, u_a, W, v_a, POW3[ka]};
        while (top > 0) {
            Frame f = stack[--top];
            if (f.h >= 1 && f.B <= f.A && f.z0 > 0 && f.z0 < f.x0) {
                uint32_t rh = (uint32_t)(f.x0 % POW3[f.h]);
                if (!REV_EXCL[f.h][rh]) {
                    kb_push(&buckets[f.h], rh);
                    if ((f.A - f.B) <= (f.x0 - f.z0)) {
                        gneg_le0_seen++;
                    } else if (triple_verified < 8) {
                        /* Directly execute triple-map check (T_{3,1}, T_{3,-1}, G=JCJ) for n=0..3 */
                        for (int n = 0; n < 4; n++) {
                            i128 cx = (i128)f.x0 + (i128)f.A * n;
                            i128 cz = (i128)f.z0 + (i128)f.B * n;
                            i128 mx = (i128)(f.A - f.x0) + (i128)f.A * n;
                            i128 mz = (i128)(f.B - f.z0) + (i128)f.B * n;
                            i128 gx = mx - 1, gz = mz - 1;
                            if (!(cz > 0 && cz < cx && mz > 0 && mz < mx && gz >= 0 && gz < gx)) {
                                fprintf(stderr, "FAIL ordering check\n"); exit(1);
                            }
                            for (int i = 0; i < L; i++) {
                                cx = T_q(cx, 1); mx = T_q(mx, -1); gx = G_map(gx);
                            }
                            for (int i = 0; i < f.s; i++) {
                                cz = T_q(cz, 1); mz = T_q(mz, -1); gz = G_map(gz);
                            }
                            if (cx != cz || mx != mz || gx != gz) {
                                fprintf(stderr, "FAIL triple-map execution check\n"); exit(1);
                            }
                        }
                        triple_verified++;
                    }
                    continue;
                }
            }
            if (f.s == max_s) continue;
            int rem_s = max_s - f.s;
            int max_odds = (rem_s < (f.m_rem + K - f.h)) ? rem_s : (f.m_rem + K - f.h);
            if ((u128)f.B * POW2[max_odds] > (u128)f.A * POW3[max_odds]) continue;

            int rem_after = rem_s - 1;
            int mo_e = (rem_after < (f.m_rem + K - f.h)) ? rem_after : (f.m_rem + K - f.h);
            if ((u128)(2ULL * f.B) * POW2[mo_e] <= (u128)f.A * POW3[mo_e]) {
                stack[top++] = (Frame){f.s + 1, f.h, f.m_rem, f.x0, f.A, 2ULL * f.z0, 2ULL * f.B};
            }
            if (f.m_rem >= 1) {
                if ((2ULL * f.z0 - 1ULL) % 3ULL == 0) {
                    uint64_t nz = (2ULL * f.z0 - 1ULL) / 3ULL;
                    if (nz > 0) {
                        stack[top++] = (Frame){f.s + 1, f.h, f.m_rem - 1, f.x0, f.A, nz, 2ULL * (f.B / 3ULL)};
                    }
                }
            } else if (f.h < K) {
                uint64_t r = ((2ULL + 3ULL - (f.z0 % 3ULL)) * (f.B % 3ULL)) % 3ULL;
                uint64_t nx0 = f.x0 + f.A * r;
                int nh = f.h + 1;
                if (!REV_EXCL[nh][nx0 % POW3[nh]]) {
                    uint64_t nz = (2ULL * (f.z0 + f.B * r) - 1ULL) / 3ULL;
                    if (nz > 0) {
                        stack[top++] = (Frame){f.s + 1, nh, 0, nx0, 3ULL * f.A, nz, 2ULL * f.B};
                    }
                }
            }
        }

        /* Exact antichain count across h = 1..K using O(h) mark lookups, then clean touched marks */
        uint64_t u_kill = 0;
        for (int h = 1; h <= K; h++) {
            for (int i = 0; i < buckets[h].len; i++) {
                uint32_t rh = buckets[h].items[i].rh;
                if (mark[h][rh]) continue;
                int covered = 0;
                for (int hp = 1; hp < h; hp++) {
                    if (mark[hp][rh % POW3[hp]]) { covered = 1; break; }
                }
                if (!covered) {
                    mark[h][rh] = 1;
                    /* Attribute a surviving lift to its first mixed witness.
                     * An older mixed exclusion can now be excluded in reverse. */
                    res.at_depth[h] += VK_COUNTS[h][rh];
                    u_kill += VK_COUNTS[h][rh];
                    if (BEATTY_JUMP[h] == 1) beatty_jump1_kills++;
                }
            }
        }
        for (size_t i=0; i<losses; ++i) {
            for (int h=K; h>0; --h) {
                if (mark[h][lost[i]%POW3[h]]) {
                    res.overlap_next++;
                    break;
                }
            }
        }
        for (int h = 1; h <= K; h++) {
            for (int i = 0; i < buckets[h].len; i++) {
                mark[h][buckets[h].items[i].rh] = 0;
            }
        }
        total_killed += u_kill;
    }

    free(lost);
    free(stack);
    free(surv_fwd);
    for (int h = 0; h <= K; h++) {
        free(mark[h]);
        free(buckets[h].items);
    }

    res.L = L; res.K = K; res.n_unc = n_unc; res.n_fwd = n_fwd;
    res.crt_surv = crt_surv;
    res.extra_killed = total_killed;
    res.rem_after = crt_surv - total_killed;
    res.total_mod = W * MK;
    res.triple_verified = triple_verified;
    res.gneg_le0_seen = gneg_le0_seen;
    res.beatty_jump1_kills = beatty_jump1_kills;
    return res;
}

int main(void) {
    init_powers();
    build_reverse_sieve(K_MAX);

    /* 1. Verify exact reverse sieve V_K counts through K = 14 (mod 3^14 = 4,782,969) */
    uint64_t rev_cnt[K_MAX + 1];
    for (int k = 1; k <= K_MAX; k++) {
        uint64_t c = 0;
        for (uint64_t r = 0; r < POW3[k]; r++) c += REV_EXCL[k][r];
        rev_cnt[k] = c;
    }
    if (rev_cnt[1] != 1 || rev_cnt[2] != 4 || rev_cnt[4] != 37 ||
        rev_cnt[6] != 335 || rev_cnt[8] != 3039 || rev_cnt[10] != 27435 ||
        rev_cnt[12] != 247889 || rev_cnt[14] != 2233499) {
        fprintf(stderr, "FAIL reverse sieve baseline mismatch\n");
        return 1;
    }
    for (int k = 1; k <= 6; k++) verify_L0_unified_tree(k);
    printf("PASS [1] Reverse expanding sieve V_1..V_14 exact (V_10=%llu/59049, V_12=%llu/531441, V_14=%llu/4782969; L=0 tree matches V_1..V_6)\n",
           (unsigned long long)rev_cnt[10],
           (unsigned long long)rev_cnt[12],
           (unsigned long long)rev_cnt[14]);

    /* 2. Exhaustive inverted affine-line mixed-prime ladder up to U_18 x V_14 (1.25 trillion modulus!) */
    int pairs[][2] = {
        {7, 4}, {8, 6}, {10, 6}, {10, 8}, {12, 8},
        {12, 10}, {14, 10}, {14, 12}, {16, 12}, {18, 12}, {18, 14}
    };
    int npairs = (int)(sizeof(pairs) / sizeof(pairs[0]));
    RunRes prior = {0};
    for (int i = 0; i < npairs; i++) {
        int next_k = (i+1 < npairs && pairs[i+1][0] == pairs[i][0]) ? pairs[i+1][1] : 0;
        RunRes r = run_inverted_level(pairs[i][0], pairs[i][1], next_k);
        /* Cross-check exact Python reference values */
        if (r.L == 7 && r.K == 4 && (r.crt_surv != 484 || r.extra_killed != 9)) {
            fprintf(stderr, "FAIL U_7xV_4 mismatch\n"); return 1;
        }
        if (r.L == 12 && r.K == 10 && (r.crt_surv != 4552416ULL || r.extra_killed != 283482ULL)) {
            fprintf(stderr, "FAIL U_12xV_10 mismatch\n"); return 1;
        }
        if (r.L == 14 && r.K == 10 && (r.crt_surv != 13783704ULL || r.extra_killed != 867138ULL)) {
            fprintf(stderr, "FAIL U_14xV_10 mismatch\n"); return 1;
        }
        if (r.L == 16 && r.K == 12 && (r.crt_surv != 386481376ULL || r.extra_killed != 29016272ULL)) {
            fprintf(stderr, "FAIL U_16xV_12 mismatch\n"); return 1;
        }
        if (r.L == 18 && r.K == 14 && (r.crt_surv != 11727562000ULL || r.extra_killed != 927658982ULL)) {
            fprintf(stderr, "FAIL U_18xV_14 mismatch\n"); return 1;
        }
        if (r.gneg_le0_seen != 0) {
            fprintf(stderr, "FAIL unexpected G_- <= 0 on surviving U_%d x V_%d\n", r.L, r.K); return 1;
        }
        if (r.beatty_jump1_kills != 0) {
            fprintf(stderr, "FAIL Beatty Selection Law violated on U_%d x V_%d\n", r.L, r.K); return 1;
        }
        uint64_t total = 0, inherited = 0;
        for (int h = 1; h <= r.K; ++h) {
            total += r.at_depth[h];
            if (h <= prior.K) inherited += r.at_depth[h];
        }
        if (total != r.extra_killed || total > r.crt_surv) return 1;
        printf("U_%d x V_%d | mod=%llu | unc=%d -> U=%d | CRT=%llu | mixed=%llu | rem=%llu | excluded=%llu | replayed=%llu\n",
               r.L, r.K, (unsigned long long)r.total_mod, r.n_unc, r.n_fwd,
               (unsigned long long)r.crt_surv, (unsigned long long)total,
               (unsigned long long)r.rem_after, (unsigned long long)(r.total_mod-r.rem_after),
               (unsigned long long)r.triple_verified);
        if (prior.L == r.L && prior.K < r.K) {
            uint64_t lifts = POW3[r.K-prior.K];
            uint64_t old_mixed = lifts*prior.extra_killed;
            uint64_t old_crt = lifts*prior.crt_surv;
            if (inherited > old_mixed || r.crt_surv > old_crt ||
                old_mixed-inherited > old_crt-r.crt_surv) return 1;
            uint64_t overlap = old_mixed-inherited;
            if (overlap != prior.overlap_next) {
                fprintf(stderr, "FAIL mixed and reverse overlap at U_%d x V_%d\n", r.L, r.K);
                return 1;
            }
            uint64_t reverse = old_crt-r.crt_surv-overlap;
            uint64_t mixed = total-inherited;
            if (lifts*prior.rem_after != reverse+mixed+r.rem_after) return 1;
            printf("  K=%d to %d | already excluded=%llu | new reverse=%llu | new mixed=%llu | net=%llu\n",
                   prior.K, r.K, (unsigned long long)overlap, (unsigned long long)reverse,
                   (unsigned long long)mixed, (unsigned long long)(reverse+mixed));
        }
        prior = r;
    }

    for (int k = 0; k <= K_MAX; k++) {
        free(REV_EXCL[k]);
        if (VK_COUNTS[k]) free(VK_COUNTS[k]);
    }
    printf("PASS [2] Exact survivor and exclusion counts, strict gaps and sampled three-map trajectories\n");
    return 0;
}
