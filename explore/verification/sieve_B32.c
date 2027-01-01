#include <errno.h>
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

/* The odd step is x -> (3x + SIEVE_ADD)/2 for an odd SIEVE_ADD.  The sieve is the 3x+1 sieve, so it is 1.
   Building with -DSIEVE_ADD=5 gives the 3x+5 map, which has the cycle 19 -> 31 -> 49 -> 76 -> 38 -> 19:
   three odd steps in five, and 2^5 = 32 > 27 = 3^3, so start 19 reaches its first crossing at j = 5
   and is back at 19.  That build must stop with "FAIL crossed j=5 u=19 v=19".  verify_all.sh runs it,
   so the comparison that reports a failure is seen to report one.
   The 3x-1 map cannot serve as this control.  Its value after j steps with k odd ones is below
   3^k x / 2^j, so at a first crossing it has always descended; its cycles (5 -> 7 -> 10 -> 5 has two
   odd steps in three, 9 > 8) never reach a crossing, and that build ends at the step limit instead. */
#ifndef SIEVE_ADD
#define SIEVE_ADD 1
#endif

int main(int argc, char **argv) {
    const int H = 20;
    const uint32_t W = 1U << H;
    const uint64_t ADD = (uint64_t)(int64_t)(SIEVE_ADD);   /* -1 wraps, so 3x + ADD is 3x - 1 */
    uint64_t U_MAX = 6081563214ULL;
    if (argc > 2) {
        fprintf(stderr, "REFUSED: one optional argument, the largest start to check\n");
        return 64;
    }
    if (argc == 2) {
        /* A range that cannot be read, an empty range and a range whose starts would wrap in 64 bits
           are refused.  strtoull alone returns 0 for "invalid", which the loop below would report as
           a pass over no starts, and 2^64 - 1 for "-1", on which x0 wraps and the loop never ends. */
        const char *s = argv[1];
        char *end = NULL;
        errno = 0;
        unsigned long long parsed = strtoull(s, &end, 10);
        if (s[0] < '0' || s[0] > '9' || *end != '\0' || errno == ERANGE
            || parsed == 0 || parsed > UINT64_MAX - (uint64_t)W) {
            fprintf(stderr, "REFUSED: '%s' is not a largest start between 1 and 2^64 - 2^%d - 1\n", s, H);
            return 64;
        }
        U_MAX = parsed;
    }

    clock_t t0 = clock();
    uint64_t pow3[40];
    pow3[0] = 1;
    for (int i = 1; i < 40; i++) pow3[i] = pow3[i - 1] * 3ULL;

    /* Each buffer keeps its own capacity.  With one shared capacity, growing one buffer and then
       exchanging the two would leave the other smaller than the capacity recorded for it. */
    size_t cap_cur = 65536, cap_nxt = 65536;
    State *cur = (State *)malloc(cap_cur * sizeof(State));
    State *nxt = (State *)malloc(cap_nxt * sizeof(State));
    if (!cur || !nxt) { fprintf(stderr, "OUT OF MEMORY\n"); return 4; }
    size_t n_cur = 1;
    cur[0] = (State){1, 1, (3ULL + ADD) >> 1};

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
                uint64_t v_c = r_bit ? ((3ULL * v_in + ADD) >> 1) : (v_in >> 1);
                uint64_t M_c = M * (r_bit ? 3ULL : 1ULL);
                if ((uint64_t)Wj > M_c) {
                    if (u_c > 1 && v_c >= u_c) {
                        fprintf(stderr, "FAIL crossed j=%d u=%u v=%llu\n", j, u_c, (unsigned long long)v_c);
                        return 1;
                    }
                    crossed_ok++;
                } else {
                    if (n_nxt >= cap_nxt) {
                        cap_nxt *= 2;
                        State *grown = (State *)realloc(nxt, cap_nxt * sizeof(State));
                        if (!grown) { fprintf(stderr, "OUT OF MEMORY\n"); return 4; }
                        nxt = grown;
                    }
                    nxt[n_nxt++] = (State){u_c, k_c, v_c};
                }
            }
        }
        State *tmp = cur; cur = nxt; nxt = tmp;
        size_t tmp_cap = cap_cur; cap_cur = cap_nxt; cap_nxt = tmp_cap;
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
                    x = (3 * x + (u128)(__int128)(SIEVE_ADD)) >> 1;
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
