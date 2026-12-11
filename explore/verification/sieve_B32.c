#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <time.h>

typedef unsigned __int128 u128;

typedef struct {
    uint32_t u;
    uint32_t k;
    uint64_t v;
} State;

int main(int argc, char **argv) {
    uint64_t U_MAX = 6081563214ULL;
    if (argc > 1) U_MAX = strtoull(argv[1], NULL, 10);

    clock_t t0 = clock();
    const int H = 20;
    const uint32_t W = 1U << H;
    uint64_t pow3[40];
    pow3[0] = 1;
    for (int i = 1; i < 40; i++) pow3[i] = pow3[i - 1] * 3ULL;

    size_t cap = 65536;
    State *cur = (State *)malloc(cap * sizeof(State));
    State *nxt = (State *)malloc(cap * sizeof(State));
    size_t n_cur = 1;
    cur[0] = (State){1, 1, 2};

    uint64_t crossed_ok = 0;
    for (int j = 2; j <= H; j++) {
        uint32_t W_prev = 1U << (j - 1);
        uint32_t Wj = 1U << j;
        size_t n_nxt = 0;
        for (size_t idx = 0; idx < n_cur; idx++) {
            uint32_t u = cur[idx].u;
            uint32_t k = cur[idx].k;
            uint64_t v = cur[idx].v;
            uint64_t M = pow3[k];
            for (int bit = 0; bit < 2; bit++) {
                uint32_t u_c = u + (bit ? W_prev : 0);
                uint64_t v_in = v + (bit ? M : 0);
                int r_bit = (int)(v_in & 1ULL);
                uint32_t k_c = k + (uint32_t)r_bit;
                uint64_t v_c = r_bit ? ((3ULL * v_in + 1ULL) >> 1) : (v_in >> 1);
                uint64_t M_c = M * (r_bit ? 3ULL : 1ULL);
                if ((uint64_t)Wj > M_c) {
                    if (u_c > 1 && v_c >= u_c) {
                        fprintf(stderr, "FAIL crossed j=%d u=%u v=%llu\n", j, u_c, (unsigned long long)v_c);
                        return 1;
                    }
                    crossed_ok++;
                } else {
                    if (n_nxt >= cap) {
                        cap *= 2;
                        nxt = (State *)realloc(nxt, cap * sizeof(State));
                    }
                    nxt[n_nxt++] = (State){u_c, k_c, v_c};
                }
            }
        }
        State *tmp = cur; cur = nxt; nxt = tmp;
        n_cur = n_nxt;
    }

    // Exact bitlen(3^k) table for k = 0..1023
    uint32_t big3[128];
    int n_words = 1;
    big3[0] = 1;
    int m_of_k[1024];
    m_of_k[0] = 1;
    for (int k = 1; k < 1024; k++) {
        uint64_t carry = 0;
        for (int w = 0; w < n_words; w++) {
            uint64_t prod = (uint64_t)big3[w] * 3ULL + carry;
            big3[w] = (uint32_t)prod;
            carry = prod >> 32;
        }
        if (carry) big3[n_words++] = (uint32_t)carry;
        int top_bits = 32 - __builtin_clz(big3[n_words - 1]);
        m_of_k[k] = (n_words - 1) * 32 + top_bits;
    }

    const u128 OVERFLOW_LIM = ((u128)1 << 124);
    uint64_t survivors_checked = 0;
    int max_tau = 0;
    uint64_t max_tau_x = 0;

    for (size_t idx = 0; idx < n_cur; idx++) {
        uint64_t u0 = cur[idx].u;
        int k0 = (int)cur[idx].k;
        uint64_t v0 = cur[idx].v;
        u128 M0 = pow3[k0];
        for (uint64_t t = 0; ; t++) {
            uint64_t x0 = u0 + t * (uint64_t)W;
            if (x0 > U_MAX) break;
            u128 x = (u128)v0 + (u128)t * M0;
            int k = k0;
            int j = H;
            while (j < m_of_k[k]) {
                j++;
                if (x & 1) {
                    if (x > OVERFLOW_LIM) { fprintf(stderr, "OVERFLOW at x0=%llu\n", (unsigned long long)x0); return 2; }
                    x = (3 * x + 1) >> 1;
                    k++;
                    if (k >= 1023) { fprintf(stderr, "K_LIM at x0=%llu\n", (unsigned long long)x0); return 3; }
                } else {
                    x >>= 1;
                }
            }
            if (x >= (u128)x0) {
                fprintf(stderr, "FIRST-CROSSING FAIL at x0=%llu j=%d k=%d\n", (unsigned long long)x0, j, k);
                return 1;
            }
            survivors_checked++;
            if (j > max_tau) {
                max_tau = j;
                max_tau_x = x0;
            }
        }
    }
    double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("EXACT 128-BIT I_20 SIEVE PASS IN %.3fs (INDEPENDENT OF EXTERNAL 2^40/2^71 SWEEPS; ZERO FAILURES, ZERO OVERFLOWS):\n", dt);
    printf("  U_MAX             = %llu\n", (unsigned long long)U_MAX);
    printf("  I_20 survivors    = %zu / %u (%.3f%% auto-masked)\n", n_cur, W, 100.0 * (1.0 - (double)n_cur / W));
    printf("  Checked survivors = %llu (all descend strictly at exact first crossing!)\n", (unsigned long long)survivors_checked);
    printf("  Max tau observed  = %d at x0 = %llu\n", max_tau, (unsigned long long)max_tau_x);
    free(cur); free(nxt);
    return 0;
}
