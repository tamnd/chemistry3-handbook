/* S15, chapter 4: the share of carbon in up to eight compounds, over lines at the multiples of a proposed number; see figure.yaml. */
chbFigure("read-the-column", (function () {
  var W = 440, H = 250, MARK = "#0F6868", RED = "#B91C1C", X0 = 138, K = 4.7, ROWS = [
    { en: "carbon monoxide", vi: "carbon monoxide", s: 12 }, { en: "carbon dioxide", vi: "carbon dioxide", s: 12 },
    { en: "ethylene", vi: "ethylene", s: 24 }, { en: "propylene", vi: "propylene", s: 36 },
    { en: "acetic acid", vi: "acetic acid", s: 24 }, { en: "acetic anhydride", vi: "acetic anhydride", s: 48 },
    { en: "alcohol", vi: "cồn", s: 24 }, { en: "ether", vi: "ether", s: 48 },
  ];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var broken = 0, smallest = 99, i;
      for (i = 0; i < v.rows; i++) {
        if (ROWS[i].s % v.piece) broken += 1;
        smallest = Math.min(smallest, ROWS[i].s);
      }
      return { smallest: smallest, broken: broken, say: broken ? "broken" : v.piece < 12 ? "pairs" : v.rows === 8 ? "good" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, p, x, y, r, ok, col;
      function word(x, y, words, cls, more) { out += '<text class="' + (cls || "lab") + '" x="' + t.f2(x) + '" y="' + y + '"' + (more || "") + ">" + words + "</text>"; }
      for (i = 0; i < v.rows; i++) {
        r = ROWS[i]; y = 8 + 25 * i; ok = r.s % v.piece === 0; col = ok ? MARK : RED;
        word(X0 - 8, y + 14, vi ? r.vi : r.en, "lab", ' text-anchor="end"');
        out += '<rect x="' + X0 + '" y="' + y + '" width="' + t.f2(K * r.s) + '" height="18" rx="2" fill="' + (ok ? "#B7D0D0" : "#F1CFCD") + '" style="stroke:' + mix(col, 78) + '" stroke-width="1.4"/>';
        word(X0 + K * 48 + 14, y + 14, r.s + (ok ? "" : vi ? " lệch" : " no"), "lab", ' style="fill:' + mix(col, 78) + '"');
      }
      for (p = 0; p <= 48; p += v.piece) {
        x = X0 + K * p;
        out += '<line x1="' + t.f2(x) + '" y1="4" x2="' + t.f2(x) + '" y2="212" style="stroke:var(--ink, #1a1a1a)" stroke-width="1"' + (p ? ' stroke-dasharray="4 3"' : "") + "/>";
        word(x, 225, String(p), "num", ' text-anchor="middle"');
      }
      word(X0 + K * 24, 243, vi ? "carbon trong một phân tử" : "carbon in one molecule", "lab", ' text-anchor="middle"');
      return out;
    },
  };
})());
