/* Atoms that move by the laws of mechanics in a box whose sides lead back into each other, and round beads in a tray that only may not
   overlap. Lengths in nm (atoms) or mm (beads), energy divided by k in K, time in ps. Nothing here is measured.

   cc -O2 -o count raw/count.c -lm
   ./count atoms T RHO SEED START STEPS [HOT]   the shells (r, g), the energy of an atom from the pairs, and the places at the end.
                                          The atoms begin as a crystal. With HOT, the first HOT steps are at 300 K, so that it melts.
   ./count beads N SIDE WALLS SEED START ROUNDS EVERY SHOW   the rings (r, g), and SHOW of the pictures  */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SIGMA 0.3486                 /* nm, the smooth pair curve of Chapter 10 */
#define DEPTH 118.0                  /* K */
#define MASS (0.039948 / 8.314462618 * 1e6)   /* argon, K ps2 / nm2 */
#define N 500
#define END 1.4                      /* nm, last distance and cut of the forces */
#define SHELL 0.01                   /* nm */
#define DT 0.008                     /* ps */

static unsigned long long s[2];
static unsigned long long next(void) {          /* xorshift128+, the same numbers on every machine */
  unsigned long long a = s[0], b = s[1];
  s[0] = b; a ^= a << 23; s[1] = a ^ b ^ (a >> 17) ^ (b >> 26);
  return s[1] + b;
}
static double chance(void) { return (next() >> 11) / 9007199254740992.0; }
static void seed(long n) { s[0] = 88172645463325252ULL + (unsigned long long)n; s[1] = 1181783497276652981ULL * (unsigned long long)(n + 1); for (int i = 0; i < 50; i++) next(); }
static double bell(void) { return sqrt(-2 * log(1 - chance())) * cos(2 * M_PI * chance()); }

static double x[N][3], v[N][3], f[N][3], side, cut;
static double hist[2000];

static double force(int look) {
  double u = 0;
  memset(f, 0, sizeof f);
  for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
    double d[3], r2 = 0;
    for (int k = 0; k < 3; k++) { d[k] = x[i][k] - x[j][k]; d[k] -= side * rint(d[k] / side); r2 += d[k] * d[k]; }
    if (r2 >= cut * cut) continue;
    double a = SIGMA * SIGMA / r2, b = a * a * a, w = 24 * DEPTH * (2 * b * b - b) / r2;
    u += 4 * DEPTH * (b * b - b);
    for (int k = 0; k < 3; k++) { f[i][k] += w * d[k]; f[j][k] -= w * d[k]; }
    if (look) hist[(int)(sqrt(r2) / SHELL)] += 1;
  }
  return u;
}

static void atoms(char **a, long hot) {
  double end = atof(a[0]), t = hot ? 300 : end, rho = atof(a[1]), sum = 0, base[4][3] = {{0, 0, 0}, {0, .5, .5}, {.5, 0, .5}, {.5, .5, 0}};
  long start = atol(a[3]), steps = atol(a[4]), seen = 0;
  seed(atol(a[2]));
  side = cbrt(N / rho); cut = END < side / 2 ? END : side / 2;
  for (int i = 0; i < N; i++) {
    int c = i / 4, p[3] = {c / 25, c / 5 % 5, c % 5};
    for (int k = 0; k < 3; k++) { x[i][k] = (p[k] + base[i % 4][k]) / 5 * side; v[i][k] = bell() * sqrt(t / MASS); }
  }
  force(0);
  for (long n = -hot; n < start + steps; n++) {
    if (n == 0) t = end;
    int look = n >= start && n % 10 == 0;
    for (int i = 0; i < N; i++) for (int k = 0; k < 3; k++) { v[i][k] += f[i][k] / MASS * DT / 2; x[i][k] += v[i][k] * DT; }
    double u = force(look);
    for (int i = 0; i < N; i++) for (int k = 0; k < 3; k++) v[i][k] += f[i][k] / MASS * DT / 2;
    if (look) { sum += u; seen++; }
    if (n % 20 == 0) for (int i = 0; i < N; i++) if (chance() < (n < start ? 0.2 : 0.02)) for (int k = 0; k < 3; k++) v[i][k] = bell() * sqrt(t / MASS);
  }
  double c3 = pow(SIGMA / cut, 3), tail = 8 * M_PI * rho * DEPTH * pow(SIGMA, 3) * (c3 * c3 * c3 / 9 - c3 / 3);
  printf("u %.1f\n", sum / seen / N + tail);
  for (int b = 0; (b + 1) * SHELL <= cut + 1e-9; b++) {
    double lo = b * SHELL, hi = lo + SHELL, room = 4 * M_PI / 3 * (hi * hi * hi - lo * lo * lo);
    printf("g %.3f %.4f\n", lo + SHELL / 2, hist[b] / seen * 2 / N / (rho * room));
  }
  for (int i = 0; i < N; i++) printf("p %.4f %.4f %.4f\n", x[i][0] - side * floor(x[i][0] / side), x[i][1] - side * floor(x[i][1] / side), x[i][2] - side * floor(x[i][2] / side));
}

static void beads(char **a) {
  int n = atoi(a[0]), walls = atoi(a[2]);
  double l = atof(a[1]), d = 6, (*p)[2] = malloc(sizeof(double[2]) * n), ring = 0.25;
  long start = atol(a[4]), rounds = atol(a[5]), every = atol(a[6]), show = atol(a[7]), seen = 0;
  int k = (int)ceil(sqrt(n));
  double in = walls ? d / 2 : 0, gap = (l - 2 * in) / k;
  seed(atol(a[3]));
  if (gap >= d) for (int i = 0; i < n; i++) { p[i][0] = in + (i % k + .5) * gap; p[i][1] = in + (i / k + .5) * gap; }
  else { fprintf(stderr, "too full\n"); exit(1); }
  for (long q = 0; q < start + rounds; q++) {
    for (int i = 0; i < n; i++) {
      double z[2]; int ok = 1;
      for (int m = 0; m < 2; m++) {
        z[m] = p[i][m] + 3 * (2 * chance() - 1);
        if (walls) ok &= z[m] >= in && z[m] <= l - in; else z[m] -= l * floor(z[m] / l);
      }
      for (int j = 0; ok && j < n; j++) if (j != i) {
        double r2 = 0;
        for (int m = 0; m < 2; m++) { double e = z[m] - p[j][m]; if (!walls) e -= l * rint(e / l); r2 += e * e; }
        ok = r2 >= d * d;
      }
      if (ok) { p[i][0] = z[0]; p[i][1] = z[1]; }
    }
    if (q < start || (q - start) % every) continue;
    if (seen < show) for (int i = 0; i < n; i++) printf("p %ld %.2f %.2f\n", seen + 1, p[i][0], p[i][1]);
    seen++;
    if (!walls) for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
      double r2 = 0;
      for (int m = 0; m < 2; m++) { double e = p[i][m] - p[j][m]; e -= l * rint(e / l); r2 += e * e; }
      if (r2 < 36 * 36) hist[(int)(sqrt(r2) / ring)] += 1;
    }
  }
  if (!walls) for (int b = 0; b < 144; b++)
    printf("g %.3f %.4f\n", (b + .5) * ring, hist[b] / seen * 2 / n / (n / (l * l) * M_PI * ring * ring * (2 * b + 1)));
}

int main(int c, char **a) {
  if ((c == 7 || c == 8) && !strcmp(a[1], "atoms")) atoms(a + 2, c == 8 ? atol(a[7]) : 0);
  else if (c == 10 && !strcmp(a[1], "beads")) beads(a + 2);
  else { fprintf(stderr, "see the head of count.c\n"); return 1; }
  return 0;
}
