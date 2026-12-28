/* E3, chapter 14: 2n people, 3 in 10 of them smokers, and a lot puts them into two groups of n. The typical gap is the formula of
   the chapter, the square root of 2 p (1 - p) / n. */
chbFigure("lots-for-two-groups", (function () {
  var W = 400, H = 226, SMOKE = "#44403C", A = "#0F6868", B = "#B45309";

  // Random numbers between 0 and 1 (mulberry32), the same ones for the same draw in each browser.
  function luck(seed) {
    var a = seed >>> 0;
    return function () {
      var t;
      a = (a + 0x6D2B79F5) >>> 0;
      t = Math.imul(a ^ (a >>> 15), a | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  // The people in the order of the lots: the first n are group A.
  function people(n, draw) {
    var next = luck(7919 * draw + 7), all = [], i, j, keep;
    for (i = 0; i < 2 * n; i++) all.push(i < Math.round(0.6 * n));
    for (i = 2 * n - 1; i > 0; i--) {
      j = Math.floor(next() * (i + 1));
      keep = all[i]; all[i] = all[j]; all[j] = keep;
    }
    return all;
  }
  function smokers(list) { return list.filter(function (s) { return s; }).length; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = people(v.n, v.draw), a = smokers(all.slice(0, v.n)), b = smokers(all.slice(v.n));
      var gap = 100 * Math.abs(a - b) / v.n, typical = 100 * Math.sqrt(0.42 / v.n);
      return { a: a, b: b, gap: gap, typical: typical, say: gap <= typical ? "even" : gap <= 2 * typical ? "wide" : "odd" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = people(v.n, v.draw), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function person(x, y, dark) {
        var look = dark ? ink("fill", SMOKE) + ";" + ink("stroke", SMOKE) : "fill:none;" + ink("stroke", "#777777");
        out.push('<path d="M' + (x - 7) + " " + (y + 13) + "a7 7 0 0 1 14 0z" + '" stroke-width="1.2" style="' + look + '"/>');
        out.push('<circle cx="' + x + '" cy="' + y + '" r="4" stroke-width="1.2" style="' + look + '"/>');
      }
      [0, 1].forEach(function (g) {
        var x0 = g ? 208 : 8, hex = g ? B : A;
        out.push('<rect x="' + x0 + '" y="24" width="184" height="172" rx="6" stroke-width="1.6" style="fill:none;' + ink("stroke", hex) + '"/>');
        out.push('<text class="lab" x="' + (x0 + 92) + '" y="16" text-anchor="middle" style="' + ink("fill", hex) + '">' + (vi ? "nhóm " : "group ") + "AB"[g] + "</text>");
        all.slice(g * v.n, (g + 1) * v.n).forEach(function (dark, k) { person(x0 + 16 + 17 * (k % 10), 38 + 26 * Math.floor(k / 10), dark); });
        out.push('<text class="lab" x="' + (x0 + 92) + '" y="214" text-anchor="middle">' + (g ? m.b : m.a) + (vi ? " trong " + v.n + " người hút" : " of " + v.n + " smoke") + "</text>");
      });
      return out.join("");
    },
  };
})());
