/* E1, chapter 4: a film of cream in two halves, thin and thick; see figure.yaml. The still picture is figs/E1/e1-04-uneven-film.py. */
chbFigure("uneven-film", (function () {
  var W = 400, H = 236, X = [40, 204], WIDE = 156, FLOOR = 150, FULL = 34, CREAM = "#B45309", UVB = "#BE123C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function through(n, t) { return Math.pow(n, -t); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.s / 100, a = through(v.spf, 1 - s), b = through(v.spf, 1 + s), mean = (a + b) / 2;
      return { thin: 100 * a, thick: 100 * b, left: 1 / mean, share: Math.round((100 * a) / (a + b)), say: v.s === 0 ? "even" : v.s === 100 ? "bare" : "uneven" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", s = v.s / 100, k, i, h, x, part, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="40" y="' + FLOOR + '" width="320" height="62" fill="#EFCDB2"/>');
      for (k = 0; k < 2; k++) {
        h = FULL * (k ? 1 + s : 1 - s); part = (k ? m.thick : m.thin) / 100;
        if (h > 0) out.push('<rect x="' + X[k] + '" y="' + t.f2(FLOOR - h) + '" width="' + WIDE + '" height="' + t.f2(h) + '" fill="#FBE7B5" stroke-width="1.4" ' + ink("stroke", CREAM) + "/>");
        for (i = 0; i < 6; i++) {
          x = X[k] + 14 + 25.6 * i; y = FLOOR - Math.max(h, 0) - 3;
          out.push('<path d="M' + t.f2(x) + " 34V" + t.f2(y) + '" fill="none" stroke-width="2.2" ' + ink("stroke", UVB) + "/>");
          out.push('<path d="M' + t.f2(x) + " " + FLOOR + "V" + (FLOOR + 30) + '" fill="none" stroke-width="' + t.f2(0.15 + 2.2 * part) + '" opacity="' + t.f2(0.25 + 0.75 * part) + '" ' + ink("stroke", UVB) + "/>");
        }
        out.push('<text class="lab" x="' + (X[k] + WIDE / 2) + '" y="' + (FLOOR + 50) + '" text-anchor="middle" fill="#1a1a1a" style="fill:#1a1a1a">' + t.num(k ? m.thick : m.thin, 1) + (t.lang === "vi" ? " % đi qua" : " % passes") + "</text>");
      }
      out.push('<text class="num" x="40" y="22">' + (vi ? "ánh sáng" : "light") + '</text><text class="lab" x="360" y="22" text-anchor="end">' + (vi ? "chỉ số của cả lớp: " : "number of the film: ") + t.num(m.left, 1) + "</text>");
      out.push('<text class="num" x="200" y="228" text-anchor="middle">' + (vi ? "da" : "skin") + "</text>");
      return out.join("");
    },
  };
})());
