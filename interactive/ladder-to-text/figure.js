/* B3, chapter 13: four lanes with the stopped chains of the 18 letters after the right primer in the gene of insulin.
   Step from the shortest chain to the longest one, and the text writes itself. The still twin is figs/B3/b3-13-ladder-to-text.py. */
chbFigure("ladder-to-text", (function () {
  var W = 440, H = 330, TEXT = "TGTGCGGCTCACACCTGG", LANES = "GATC", X = 150, LANE = 46, LOW = 252, TALL = 218;
  var INK = { A: "#15803D", C: "#2563EB", G: "#A16207", T: "#C2410C" };
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, more) { return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle" ' + (more || 'class="lab"') + ">" + s + "</text>"; }
  function height(k) { return LOW - TALL * (1 - Math.exp(-0.028 * k)) / (1 - Math.exp(-0.028 * (TEXT.length - 1))); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.rung ? TEXT[v.rung - 1] : "";
      return { read: v.rung, left: TEXT.length - v.rung, say: v.rung === 0 ? "start" : v.rung === TEXT.length ? "done" : "lane-" + a.toLowerCase() };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="' + X + '" y="22" width="' + 4 * LANE + '" height="242" fill="none" class="axis"/>';
      LANES.split("").forEach(function (a, k) {
        out += text(X + (k + 0.5) * LANE, 15, a);
        if (k) out += '<path class="axis" stroke-opacity="0.25" d="M' + (X + k * LANE) + ' 22v242"/>';
      });
      TEXT.split("").forEach(function (a, k) {
        var x = X + LANES.indexOf(a) * LANE, y = height(k), now = k === v.rung - 1;
        out += '<rect x="' + (x + 7) + '" y="' + (y - 3).toFixed(1) + '" width="' + (LANE - 14) + '" height="6" rx="2.5" ' + (k < v.rung ? mix("fill", INK[a]) : 'fill="#7C8592"') + "/>";
        if (now) out += '<path class="axis" fill="none" d="M' + (X - 30) + " " + y.toFixed(1) + "h24m-7 -4l7 4l-7 4" + '"/>' + text(X + 4 * LANE + 20, y + 5, a, mix("fill", INK[a]) + ' font-size="18" font-weight="600"');
      });
      out += text(75, 254, vi ? "chuỗi ngắn" : "short chains") + text(75, 38, vi ? "chuỗi dài" : "long chains");
      out += text(22, 302, "5′") + text(418, 302, "3′");
      TEXT.split("").forEach(function (a, k) {
        var x = 38 + 20.3 * k;
        out += '<rect x="' + x.toFixed(1) + '" y="285" width="18.3" height="25" rx="2" fill="none" stroke-width="1" ' + (k < v.rung ? mix("stroke", INK[a]) : 'stroke="#7C8592" stroke-opacity="0.5"') + "/>";
        if (k < v.rung) out += text(x + 9.2, 303, a, mix("fill", INK[a]) + ' font-size="15" font-weight="600"');
      });
      return out;
    },
  };
})());
